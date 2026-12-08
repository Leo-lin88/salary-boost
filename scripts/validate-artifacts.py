#!/usr/bin/env python3
"""Dependency-free checks for Salary Boost structured artifacts."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


def validate(data, kind):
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
            errors.append("facts must be a non-empty array")
            return errors
        ids = []
        for i, fact in enumerate(facts):
            if not isinstance(fact, dict):
                errors.append(f"facts[{i}] must be an object")
                continue
            fid = fact.get("id", "")
            if not re.fullmatch(r"F[0-9]+", fid):
                errors.append(f"facts[{i}].id must match F<number>")
            ids.append(fid)
            if not fact.get("experience"):
                errors.append(f"facts[{i}].experience is required")
            if fact.get("approval") not in {"pending", "approved", "corrected"}:
                errors.append(f"facts[{i}].approval is invalid")
            claims = fact.get("claims")
            if not isinstance(claims, list) or not claims:
                errors.append(f"facts[{i}].claims must be a non-empty array")
                continue
            for j, claim in enumerate(claims):
                if not isinstance(claim, dict) or not claim.get("text") or not claim.get("sourceLocation"):
                    errors.append(f"facts[{i}].claims[{j}] needs text and sourceLocation")
                elif claim.get("origin") not in {"resume", "user_supplement"}:
                    errors.append(f"facts[{i}].claims[{j}].origin is invalid")
        if len(ids) != len(set(ids)):
            errors.append("fact IDs must be unique")
    elif kind == "job_analysis":
        job = data.get("job")
        if not isinstance(job, dict) or not job.get("title") or not job.get("jdSource"):
            errors.append("job.title and job.jdSource are required")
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
            if not sid or not source.get("url", "").startswith(("https://", "http://")):
                errors.append(f"sources[{i}] needs id and an http(s) URL")
            source_ids.append(sid)
            try:
                date.fromisoformat(source.get("accessedAt", ""))
            except ValueError:
                errors.append(f"sources[{i}].accessedAt must be YYYY-MM-DD")
            if not source.get("title") or not source.get("supports"):
                errors.append(f"sources[{i}] needs title and supports")
        if len(source_ids) != len(set(source_ids)):
            errors.append("source IDs must be unique")
        valid_sources = set(source_ids)
        for i, req in enumerate(data.get("requirements", [])):
            if not isinstance(req, dict):
                errors.append(f"requirements[{i}] must be an object")
                continue
            if req.get("match") not in {"strong", "medium", "weak", "missing"}:
                errors.append(f"requirements[{i}].match is invalid")
            for sid in req.get("sourceIds", []):
                if sid not in valid_sources:
                    errors.append(f"requirements[{i}] references unknown source ID {sid!r}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", choices=["resume_wiki", "job_analysis"], required=True)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data, args.type)
    if errors:
        print("Invalid artifact:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {args.file} ({args.type})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
