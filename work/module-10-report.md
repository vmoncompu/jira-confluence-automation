# Module 10 Completion Report

## Instruction Files
```text
instructions/create-status-report.agent.md
instructions/creating-instructions.agent.md
instructions/customize-report-format.agent.md
instructions/fetch-jira-issues.agent.md
instructions/generate-jira-jql.agent.md
instructions/identify-report-metrics.agent.md
instructions/main.agent.md
instructions/select-ui-framework.agent.md
instructions/update-confluence-status.agent.md
```

## main.agent.md Contents
```markdown
# Instructions Catalog

Check this catalog for each task and follow the relevant linked instruction file.

- [`./creating-instructions.agent.md`](./creating-instructions.agent.md) — Create, update, catalog, and configure reusable project instructions.
  + Keywords: create instruction, update instruction, instruction setup, Copilot instructions
- [`./select-ui-framework.agent.md`](./select-ui-framework.agent.md) — Evaluate and recommend a UI framework for presenting the project report or dashboard.
  + Keywords: select UI framework, choose dashboard framework, compare frontend frameworks
- [`./identify-report-metrics.agent.md`](./identify-report-metrics.agent.md) — Identify measurable report metrics and assess their data availability and suitability for association analysis.
  + Keywords: identify metrics, report metrics, metric availability, correlate metrics, data sources
- [`./customize-report-format.agent.md`](./customize-report-format.agent.md) — Interview the user and adapt report content to a suitable presentation or analysis format.
  + Keywords: customize report format, PowerPoint report, HTML report, Excel report, format report
- [`./fetch-jira-issues.agent.md`](./fetch-jira-issues.agent.md) — Fetch, normalize, and format scoped issue data from the Jira API.
  + Keywords: fetch Jira issues, Jira API, Jira issue data, format Jira data
- [`./update-confluence-status.agent.md`](./update-confluence-status.agent.md) — Prepare and safely update a Confluence page with verified project status.
  + Keywords: update Confluence, Confluence status, project status page, publish status report
- [`./generate-jira-jql.agent.md`](./generate-jira-jql.agent.md) — Generate and validate JQL queries for common reporting needs from Jira boards.
  + Keywords: generate JQL, Jira board query, Jira reporting query, JQL for sprint report
- [`./create-status-report.agent.md`](./create-status-report.agent.md) — Generate a weekly status report with Accomplishments, Blockers, and Next Week sections.
  + Keywords: status report, weekly report
```

## Sample Instruction
- File: fetch-jira-issues.agent.md
- Contents:
```markdown
- Apply this workflow when fetching, transforming, or formatting issue data from the Jira API.
- Accept a Markdown brief or collect: Jira Cloud/Data Center deployment, base URL, project/board/sprint or JQL scope, reporting period, required fields, completion rules, output format/destination, and privacy constraints.
- Read the repository specification and existing Jira connector before choosing endpoints or fields; ask for missing scope or schema decisions that change the query or output.
- Never ask the user to paste credentials; use the project's approved secret manager or environment variables and request only the minimum read permissions required.
- Confirm the Jira deployment/API version and use its authoritative API documentation; do not assume Cloud and Data Center endpoints or custom field IDs are interchangeable.
- Build the narrowest query that meets the request, request only required fields, and explicitly define whether results include completed, active, or all issues.
- Fetch every page using the API's pagination contract, deduplicate by issue key or ID, and handle rate limits using `Retry-After` and bounded retries where supported.
- Surface authentication, permission, validation, network, pagination, and malformed-response failures explicitly; do not silently return an empty or partial success.
- Normalize records to a documented schema: issue ID/key, project, type, summary when needed, status, sprint, story points, created/updated/completed/reopened timestamps, linked defects, release association, labels, and required transition history.
- Map custom fields by configured ID or verified schema; preserve unavailable or missing values as null/unknown, never substitute zero or infer completion, capacity, or dates.
- Normalize timestamps to ISO 8601 with timezone information, preserve the source timezone when relevant, and document the reporting timezone and period boundaries.
- Use the requested output; default to normalized JSON for machine consumption and offer CSV or a Markdown table for human review. Include field definitions, units, retrieval time, filters, and record counts.
- Validate field mappings, pagination completeness, deduplication, null handling, output escaping, and representative records before presenting or writing the result.
- Keep logs free of credentials and unnecessary personal data; use user identity only for explicitly approved transient matching, then pseudonymize or remove it.
- Do not fetch source code, prompts, or unrelated personal data; expose no individual productivity measures.
- For completed-sprint or story-point reporting, exclude in-progress work when required, keep comparisons within a project/team, and state that story-point sizing is relative.
```
