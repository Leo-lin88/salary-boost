# Structured artifacts and traceable research

Salary Boost remains an Agent Skill: the model conducts the interview and synthesis, while durable artifacts and small deterministic validators reduce format drift and unsupported claims. These checks do not prove that a claim is true; user confirmation and source review remain required.

## Artifacts

- `resume-wiki.json`: facts extracted from the resume or explicitly added by the user. Each fact has a stable `F#` ID, source location, origin, and approval state. Use `schemas/resume-wiki.schema.json`.
- `job-analysis.json`: target job, requirement-by-requirement match, referenced fact IDs, and web research source records. Use `schemas/job-analysis.schema.json`.
- Human-facing reports can remain Markdown/HTML, but claims should cite fact IDs and web-source IDs (for example `[F3]`, `[S2]`). Never invent a source ID or imply that a search result was verified when it was not.

For salary and market claims, record the exact URL, page title/publisher, access date, publication date when known, region, role scope, claim supported, relevant excerpt, and caveat. If the source does not disclose methodology or sample, say so. A URL alone is not adequate evidence. Store only the minimum excerpt needed; respect source terms and personal-data privacy.

## Checks

Run the standard-library validator before using artifacts in later phases:

```bash
python3 scripts/validate-artifacts.py --type resume_wiki resume-wiki.json
python3 scripts/validate-artifacts.py --type job_analysis job-analysis.json
```

The validator checks required fields, unique IDs, approval/origin states, date shape, and references to existing web source IDs. It does not validate resume truth, source credibility, or the quality of career advice; the Skill must still ask the user to confirm extracted facts and must show evidence for conclusions.

## Privacy and model routing

Write files only in the user's chosen working directory. Before processing a real resume, explain that the Skill may send resume text to the configured model or search provider; local file output does not mean local inference. Do not retain raw resume text in research records. Tell the user which artifacts were created and how to remove them.
