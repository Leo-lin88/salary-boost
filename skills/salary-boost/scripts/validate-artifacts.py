#!/usr/bin/env python3
"""Dependency-free checks for Salary Boost structured artifacts."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

FACT_ID = re.compile(r"F[0-9]+\Z")
SOURCE_ID = re.compile(r"S[0-9]+\Z")


def validate(data, kind, facts_data=None):
    errors = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]
    if data.get("schemaVersion") != "1.0":
        errors.append('schemaVersion must be "1.0"')
    if data.get("artifactType") != kind:
        errors.append(f"artifactType must be {kind!r}")
    if kind == "resume_wiki":
        facts = data.get("facts")
        if not isinstance(facts, list) or not facts:
            return errors + ["facts must be a non-empty array"]
        ids = []
        for i, fact in enumerate(facts):
            if not isinstance(fact, dict):
                errors.append(f"facts[{i}] must be an object")
                continue
            fid = fact.get("id", "")
            if not isinstance(fid, str) or not FACT_ID.fullmatch(fid):
                errors.append(f"facts[{i}].id must match F<number>")
            ids.append(fid)
            if not isinstance(fact.get("experience"), str) or not fact["experience"].strip():
                errors.append(f"facts[{i}].experience is required")
            if fact.get("approval") not in {"pending", "approved", "corrected"}:
                errors.append(f"facts[{i}].approval is invalid")
            claims = fact.get("claims")
            if not isinstance(claims, list) or not claims:
                errors.append(f"facts[{i}].claims must be a non-empty array")
                continue
            for j, claim in enumerate(claims):
                if not isinstance(claim, dict):
                    errors.append(f"facts[{i}].claims[{j}] must be an object")
                    continue
                if not isinstance(claim.get("text"), str) or not claim["text"].strip():
                    errors.append(f"facts[{i}].claims[{j}].text is required")
                if not isinstance(claim.get("sourceLocation"), str) or not claim["sourceLocation"].strip():
                    errors.append(f"facts[{i}].claims[{j}].sourceLocation is required")
                if claim.get("origin") not in {"resume", "user_supplement"}:
                    errors.append(f"facts[{i}].claims[{j}].origin is invalid")
        if len(ids) != len(set(ids)):
            errors.append("fact IDs must be unique")
        return errors
    if kind == "material_library":
        items = data.get("items")
        if not isinstance(items, list):
            return errors + ["items must be an array"]
        ids = []
        for i, item in enumerate(items):
            if not isinstance(item, dict):
                errors.append(f"items[{i}] must be an object")
                continue
            item_id = item.get("id", "")
            if not isinstance(item_id, str) or not re.fullmatch(r"M[0-9]+", item_id):
                errors.append(f"items[{i}].id must match M<number>")
            ids.append(item_id)
            if item.get("kind") not in {"decision", "method", "result", "skill"}:
                errors.append(f"items[{i}].kind is invalid")
            if not isinstance(item.get("userConfirmed"), bool):
                errors.append(f"items[{i}].userConfirmed must be boolean")
            fact_refs = item.get("sourceFactIds")
            if not isinstance(fact_refs, list) or not fact_refs or any(not isinstance(fid, str) or not FACT_ID.fullmatch(fid) for fid in fact_refs):
                errors.append(f"items[{i}].sourceFactIds must contain F<number> IDs")
            for field in ("summary", "capabilityHypothesis"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    errors.append(f"items[{i}].{field} is required")
        if len(ids) != len(set(ids)):
            errors.append("material IDs must be unique")
        if facts_data is not None:
            approved = approved_fact_ids(facts_data)
            for i, item in enumerate(items):
                if isinstance(item, dict):
                    for fid in item.get("sourceFactIds", []):
                        if fid not in approved:
                            errors.append(f"items[{i}] references missing or unapproved fact {fid!r}")
        return errors
    if kind == "job_analysis":
        job = data.get("job")
        if not isinstance(job, dict) or not job.get("title") or not job.get("jdSource"):
            errors.append("job.title and job.jdSource are required")
        requirements = data.get("requirements")
        if not isinstance(requirements, list) or not requirements:
            errors.append("requirements must be a non-empty array")
            requirements = []
        sources = data.get("sources")
        if not isinstance(sources, list):
            errors.append("sources must be an array")
            sources = []
        source_ids = []
        for i, source in enumerate(sources):
            if not isinstance(source, dict):
                errors.append(f"sources[{i}] must be an object")
                continue
            sid = source.get("id")
            if not isinstance(sid, str) or not SOURCE_ID.fullmatch(sid):
                errors.append(f"sources[{i}].id must match S<number>")
            if not isinstance(source.get("url"), str) or not source["url"].startswith(("https://", "http://")):
                errors.append(f"sources[{i}] needs an http(s) URL")
            source_ids.append(sid)
            try:
                date.fromisoformat(source.get("accessedAt", ""))
            except (TypeError, ValueError):
                errors.append(f"sources[{i}].accessedAt must be YYYY-MM-DD")
            if not source.get("title") or not isinstance(source.get("supports"), list):
                errors.append(f"sources[{i}] needs title and a supports array")
        if len(source_ids) != len(set(source_ids)):
            errors.append("source IDs must be unique")
        valid_sources = set(source_ids)
        fact_ids = approved_fact_ids(facts_data) if facts_data is not None else None
        req_ids = []
        for i, req in enumerate(requirements):
            if not isinstance(req, dict):
                errors.append(f"requirements[{i}] must be an object")
                continue
            req_id = req.get("id")
            req_ids.append(req_id)
            if not isinstance(req_id, str) or not req_id.strip() or not req.get("text"):
                errors.append(f"requirements[{i}] needs id and text")
            if req.get("match") not in {"strong", "medium", "weak", "missing"}:
                errors.append(f"requirements[{i}].match is invalid")
            evidence = req.get("evidenceFactIds")
            if not isinstance(evidence, list):
                errors.append(f"requirements[{i}].evidenceFactIds must be an array")
                evidence = []
            for fid in evidence:
                if not isinstance(fid, str) or not FACT_ID.fullmatch(fid):
                    errors.append(f"requirements[{i}] has invalid fact ID {fid!r}")
                elif facts_data is not None and fid not in fact_ids:
                    errors.append(f"requirements[{i}] references missing or unapproved fact {fid!r}")
            source_refs = req.get("sourceIds")
            if not isinstance(source_refs, list):
                errors.append(f"requirements[{i}].sourceIds must be an array")
                source_refs = []
            for sid in source_refs:
                if sid not in valid_sources:
                    errors.append(f"requirements[{i}] references unknown source ID {sid!r}")
        if len(req_ids) != len(set(req_ids)):
            errors.append("requirement IDs must be unique")
        for i, source in enumerate(sources):
            if isinstance(source, dict):
                for req_id in source.get("supports", []):
                    if req_id not in req_ids:
                        errors.append(f"sources[{i}] supports unknown requirement ID {req_id!r}")
        if facts_data is None:
            errors.append("--facts resume-wiki.json is required to verify evidenceFactIds")
        return errors
    return errors + [f"unsupported artifact type: {kind}"]


def approved_fact_ids(data):
    if not isinstance(data, dict) or not isinstance(data.get("facts"), list):
        return set()
    return {fact.get("id") for fact in data["facts"] if isinstance(fact, dict) and fact.get("approval") in {"approved", "corrected"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", choices=["resume_wiki", "material_library", "job_analysis"], required=True)
    parser.add_argument("--facts", type=Path, help="Approved resume-wiki JSON; required for cross-reference checks")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        facts_data = json.loads(args.facts.read_text(encoding="utf-8")) if args.facts else None
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.facts:
        fact_errors = validate(facts_data, "resume_wiki")
        if fact_errors:
            print("Invalid facts file:\n- " + "\n- ".join(fact_errors), file=sys.stderr)
            return 1
    errors = validate(data, args.type, facts_data)
    if errors:
        print("Invalid artifact:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {args.file} ({args.type})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
