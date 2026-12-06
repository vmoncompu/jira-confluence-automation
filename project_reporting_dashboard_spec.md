# Project Reporting Dashboard Specification

## 1. Purpose

Build a project reporting dashboard for a value articulation champion supporting two delivery teams of approximately 10 people each on one product/project. The dashboard helps the teams, product owner, and leadership review completed-sprint delivery and quality outcomes and make informed, human-reviewed decisions about balancing feature work with technical-debt reduction in upcoming sprints.

The dashboard presents evidence and candidate debt items; it does not automatically allocate capacity or claim that AI caused observed changes.

## 2. Goals and Success Measures

- Compare each team's completed work with its sprint plan over available completed sprints.
- Show team-specific throughput and size-adjusted cycle-time trends over time.
- Make quality trends visible against agreed targets: line coverage above 90% and defect leakage below 1%.
- Identify technical-debt backlog items with evidence about impact/risk and estimated size to support prioritization.
- Provide an interactive report with charts for trends, tables for issue-level evidence, and CSV/PDF export.
- Make source coverage, metric definitions, and limitations clear to readers.

The first release may start with a single completed-sprint snapshot. Historical comparisons should be shown only where validated data is available; otherwise label trend history as insufficient.

## 3. Users and Scope

### Primary users

- Value articulation champion: review delivery and quality trends and prepare upcoming capacity discussions.
- Delivery teams: review their own sprint results and evidence for candidate technical-debt work.
- Product owner: consider feature and debt trade-offs using project and team evidence.
- Leadership stakeholders: review project-level outcomes and risks.

### In scope

- One product/project delivered by two teams of approximately 10 people each.
- Agile, iterative, incremental delivery.
- Weekly data refresh and reporting based on completed two-week sprints only.
- Team-level and project-level views; story-point measures are shown separately per team.
- Historical completed-sprint comparisons when source history and definitions are sufficient.
- Candidate technical-debt issue details for human review and upcoming sprint planning.
- Interactive single-page web report with CSV and PDF export.

### Out of scope for the initial version

- AI adoption, AI usage, or AI-attributed impact reporting.
- Individual developer productivity measures, rankings, or leaderboards.
- Cross-team comparisons or roll-ups of story points.
- Automatic sprint capacity allocation or unreviewed debt prioritization decisions.
- Reporting on in-progress sprint outcomes as completed results.
- A selected dashboard framework, database, or hosting platform; these remain undecided.

## 4. Functional Requirements

### 4.1 Dashboard views

1. **Project overview**
   - Show the latest completed sprint and project-level outcomes that can be aggregated meaningfully.
   - Include reporting period, data refresh time, and data completeness.
2. **Team sprint trends**
   - Show planned versus completed work, throughput, and normalized cycle time over completed sprints for each team separately.
   - Use charts for trends and tables for details and supporting evidence.
   - Do not rank teams or combine story-point values across teams.
3. **Quality trends**
   - Show line test coverage and defect leakage over completed release/sprint periods where the data supports the measure.
   - Display the target lines (>90% coverage and <1% defect leakage), definitions, numerators/denominators, and missing-data states.
4. **Technical-debt candidates**
   - List candidate debt issues with their Jira key/link, team/project, estimated size, recorded impact/risk severity, status, and the evidence supporting prioritization.
   - Rank candidates using a transparent impact/severity-versus-effort rubric only when required fields are present and interpretable.
   - Label rankings as decision support for human review, not a prescribed capacity allocation.
5. **Metric help and data quality**
   - Explain formulas, units, sources, exclusions, and comparison limits.
   - Show missing fields, unmatched records, source coverage, and unavailable metrics explicitly.

### 4.2 Filters and reporting behavior

- Refresh source data weekly.
- Include only completed sprints in sprint outcome metrics; do not present an in-progress sprint as complete.
- Show the latest completed sprint and available historical completed-sprint trends.
- If no sprint completed since the prior refresh, retain the last valid completed-sprint result and make its period clear.
- Allow filtering by team and completed sprint/date range; project-level views may combine only mathematically compatible measures.
- Support CSV and PDF export of the selected report view, preserving the dashboard's privacy rules and metric caveats.

### 4.3 Metric definitions

| Metric | Initial definition | Notes |
|---|---|---|
| Progress versus plan | Completed story points from the sprint-start commitment divided by story points committed at sprint start, shown per team and sprint | Show scope added/removed after sprint start and carryover separately. If the denominator is zero or unavailable, show N/A. Confirm how changed scope is classified before implementation. |
| Team throughput | Sum of completed story points per team per completed sprint | Story points are relative estimates, not actual hours or universally comparable effort. Compare only within the same team using consistent sizing practices. |
| Size-adjusted cycle time | Elapsed time from the configured start event to completion divided by story points for completed stories with valid size and timestamps | Confirm start/end events and reporting unit. Show only within-team trends; do not compare normalized values across teams. |
| Test line coverage | Line coverage percentage from the agreed test/CI source for the defined project/release or completed-sprint period | Target: >90%. Source, aggregation period, and coverage semantics are open decisions. Do not treat missing coverage as zero. |
| Defect leakage | Unique production defects associated with a release divided by all unique defects associated with the same release | Target: <1%. Include pre-production and production defects in the denominator; deduplicate defects. Show numerator and denominator; show N/A if total defects are zero or unavailable. Confirm release linkage and reporting period. |
| Technical-debt candidate priority | Transparent review of recorded impact/risk severity relative to estimated effort/size | Do not calculate an arbitrary numerical ratio from ordinal severity labels. Use a documented matrix or ordering rule after scales and fields are confirmed; show the source evidence and missing fields. |

### 4.4 Team comparison and interpretation

- Display each team's story-point metrics independently; never rank teams or sum story points across them.
- Story points are relative sizing estimates within a team, not time spent or actual effort hours.
- Any project roll-up must exclude metrics whose units or aggregation are not mathematically compatible.
- Trend associations between throughput, cycle time, test coverage, and defect leakage are descriptive; do not present correlation as causation.
- Show periods, definitions, scope changes, and data completeness with baseline or trend comparisons.

## 5. Data Sources and Required Fields

| Source | Intended data | Availability |
|---|---|---|
| Jira | Project/team mapping, issue keys/types/statuses, sprint assignments, committed and completed scope, story points, completion and transition history, labels or fields identifying technical debt, size, impact/risk severity, and issue links | Source identified; project IDs, board IDs, fields, schemas, credentials, and history availability are not yet verified. |
| Confluence | Supporting project context or links to documented decisions and debt evidence, if needed | Source identified; required pages, schemas, and access are not yet verified. |
| GitHub/Git | Repository metadata, issue/PR links, timestamps, and supporting evidence for debt or defect items; source code is not required | Source identified; repositories, available metadata, and access are not yet verified. |
| Spreadsheets | Any manually maintained planning, sizing, capacity, debt-impact, or release-defect mappings not present in source systems | Source identified; workbook schema, ownership, and mappings are not yet verified. |
| CI/test system | Line coverage results by project/release or sprint | Not configured; considered for future integration. System, fields, and access remain open. |
| Defect/release source | Unique pre-production and production defects linked to the same release | Actual source system and field availability are not yet verified. |

Credentials must be configured through an approved environment or secret manager; they must not be committed or pasted into reports. Source schemas and project mappings must be validated before a metric is presented as available.

## 6. Privacy, Security, and Governance

- Expose team- and project-level results, not individual productivity views.
- Do not ingest or display prompts, source code, credentials, or unnecessary personal data.
- Restrict access to authorized team members, product owner, champion, and leadership stakeholders; authentication and role details remain to be selected.
- Apply the same privacy rules to exports as to the dashboard.
- Record source, refresh time, reporting period, metric-definition version, exclusions, and data-quality status for auditability.

## 7. Proposed Technical Shape

The implementation should preserve these logical components while technology choices remain open:

1. **Connectors/imports:** Jira, Confluence, GitHub/Git, spreadsheets, and a future CI/test and defect/release source.
2. **Normalization and mapping:** associate records with the project, team, sprint, issue, release, and evidence links; retain team identity only as needed for team-level reporting.
3. **Metric layer:** calculate completed-sprint delivery, quality trends, and transparent debt-priority evidence using versioned definitions.
4. **Presentation:** internally hosted interactive single-page web report with accessible charts, tables, metric notes, filters, and CSV/PDF export.

Refresh processing should be repeatable and idempotent. Failed or partial source refreshes must be visible and must not overwrite valid results with zeros or incomplete data.

## 8. Acceptance Criteria

- The report is an interactive single-page web application with charted trends and tabular supporting detail.
- The first release can show a single completed-sprint snapshot; historical trends appear only for validated available history.
- Only completed sprints are reported as completed outcomes, and the reporting period is visible.
- Team-level planned/completed work, throughput, and cycle-time trends remain separate; story points are never compared or rolled up across teams.
- Progress-versus-plan uses the agreed sprint-start commitment and makes scope changes/carryover visible.
- Cycle time includes only completed stories with valid dates and sizing and displays its configured definition.
- Line coverage is compared with the >90% target only when valid CI/test data is available; missing data is not shown as zero.
- Defect leakage uses unique defects for the same release, displays numerator and denominator, compares with the <1% target, and shows N/A when the denominator is unavailable or zero.
- Technical-debt candidates show size, impact/risk evidence, source links, and missing fields; priority ordering is transparent and subject to human review.
- CSV and PDF exports match the selected filters and preserve privacy and metric notes.
- Refresh timestamp, coverage, missing mappings, and source failures are visible.
- No individual productivity ranking or unsupported causal claim is presented.

## 9. Open Decisions and Risks

1. Confirm Jira project key, board IDs, team-to-project mappings, sprint calendars, and whether the teams share sprint boundaries.
2. Confirm source schemas, field IDs, API/export access, and credential configuration for Jira, Confluence, GitHub, and spreadsheets.
3. Confirm the Jira fields/labels that identify technical-debt issues and define the meaning and scale of estimated size and impact/risk severity.
4. Agree the transparent debt-prioritization matrix, including tie handling and the evidence needed to display a candidate.
5. Confirm whether sprint-start commitments are available historically and how additions, removals, and carryover are represented.
6. Confirm cycle-time start/end events, timezone, and displayed unit.
7. Identify the future CI/test source for line coverage and define its aggregation period and threshold handling.
8. Identify the defect/release source and confirm release linkage, deduplication, and how defects crossing reporting periods are assigned.
9. Confirm whether actual effort hours are required; story points alone are relative estimates and cannot report hours spent.
10. Confirm hosting, UI framework, storage, SSO/access roles, data retention, and export-generation approach.
11. Define refresh-failure ownership, notifications, and operational expectations.
