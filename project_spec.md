# Project Reporting and AI Adoption Value Dashboard

## 1. Purpose

Build a comprehensive project reporting dashboard for a value articulation champion managing two delivery teams of approximately 10 people each on one product/project. The dashboard serves two primary purposes delivered in phases:

**Phase 1 — Project Reporting Foundation:** Help teams, product owner, and leadership review completed-sprint delivery and quality outcomes and make informed, human-reviewed decisions about balancing feature work with technical-debt reduction in upcoming sprints. The dashboard presents evidence and candidate debt items; it does not automatically allocate capacity.

**Phase 2 — AI Adoption Value Articulation:** Enable executives and the value steward to assess whether AI investment in software development is producing measurable delivery and quality benefits. The dashboard distinguishes observed project outcomes from self-reported AI benefits, avoids unsupported causal claims, and avoids ranking teams.

## 2. Goals and Success Measures

### Phase 1 — Project Reporting Goals

- Compare each team's completed work with its sprint plan over available completed sprints.
- Show team-specific throughput and size-adjusted cycle-time trends over time.
- Make quality trends visible against agreed targets: line coverage above 90% and defect leakage below 1%.
- Identify technical-debt backlog items with evidence about impact/risk and estimated size to support prioritization.
- Provide an interactive report with charts for trends, tables for issue-level evidence, and CSV/PDF export.
- Make source coverage, metric definitions, and limitations clear to readers.

The first release may start with a single completed-sprint snapshot. Historical comparisons should be shown only where validated data is available; otherwise label trend history as insufficient.

### Phase 2 — AI Adoption Value Goals

- Show AI investment costs and approved, self-reported AI time savings in a transparent ROI view.
- Track normalized delivery throughput and cycle time against a pre-adoption baseline.
- Track rework and quality trends by completed sprint.
- Assign an evidence-based AI maturity level to each project and show its progression over time.
- Make data coverage, metric definitions, and limitations visible to executive readers.
- Refresh source data weekly (Phase 1) or daily (Phase 2) while reporting only completed sprints.

Success means stakeholders can assess delivery, quality, technical debt, and AI investment using traceable data and agreed formulas. The dashboard does not claim that AI alone caused a change in delivery or quality outcomes.

## 3. Users and Scope

### Primary users

- **Value articulation champion:** review delivery and quality trends, prepare upcoming capacity discussions, and assess AI investment value.
- **Delivery teams:** review their own sprint results and evidence for candidate technical-debt work.
- **Product owner:** consider feature and debt trade-offs using project and team evidence.
- **Leadership stakeholders:** review project-level outcomes, risks, and AI investment trends.
- **Executives and decision-makers:** review portfolio-level value, risks, and trends (Phase 2).
- **Data/technical administrator:** configure source access, cost assumptions, project mappings, and refresh operations.

### In scope

- One product/project delivered by two teams of approximately 10 people each.
- Agile, iterative, incremental delivery with two-week sprints.
- Weekly data refresh (Phase 1) or daily refresh (Phase 2) and reporting based on completed sprints only.
- Team-level and project-level views; story-point measures are shown separately per team.
- Historical completed-sprint comparisons when source history and definitions are sufficient.
- Candidate technical-debt issue details for human review and upcoming sprint planning.
- Interactive single-page web report with CSV and PDF export.
- **Phase 2 additions:** Coding assistants, AI-assisted code review and pull-request automation, test generation, optimization, technical-debt reduction, and AI-assisted defect triage/root-cause analysis.
- **Phase 2 additions:** A portfolio overview with separate project drill-downs. Project and team results must not be presented as a team ranking.

### Out of scope for the initial version

- AI adoption, AI usage, or AI-attributed impact reporting (deferred to Phase 2).
- Individual developer productivity measures, rankings, or leaderboards.
- Cross-team comparisons or roll-ups of story points.
- Automatic sprint capacity allocation or unreviewed debt prioritization decisions.
- Reporting on in-progress sprint outcomes as completed results.
- Storing or displaying prompt content or source code.
- Automated recommendations that assert AI caused an outcome.
- A selected dashboard framework, database, or hosting platform; these remain undecided.

## 4. Functional Requirements

### 4.1 Dashboard views

#### Phase 1 — Core Project Reporting Views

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
   - Every graph using story points must state that sizing is relative and comparisons are within a project/team only.

#### Phase 2 — AI Adoption Value Views

6. **Executive overview (AI-enhanced)**
   - Portfolio-level summary of configured AI costs, approved time-saved value, net value/ROI, delivery measures, quality/rework measures, and maturity.
   - Show each project separately and provide a portfolio roll-up where aggregation is mathematically meaningful.
   - Do not rank teams or imply that story-point estimates are comparable between teams.

7. **Project detail (AI-enhanced)**
   - Completed-sprint trends for delivery, rework, quality, costs, and maturity.
   - Drill-down to story/feature-level evidence and data coverage, without exposing individual productivity measures.

8. **AI maturity scoring**
   - Assign an evidence-based AI maturity level to each project and show its progression over time.
   - See §4.3 for detailed maturity level definitions.

### 4.2 Filters and reporting behavior

- Filter by team (Phase 1) or project (Phase 2) and completed sprint or a range of completed sprints.
- Refresh source data weekly (Phase 1) or daily (Phase 2).
- Include only completed sprints in sprint outcome metrics; do not present an in-progress sprint as complete.
- Show the latest completed sprint and available historical completed-sprint trends.
- If no sprint completed since the prior refresh, retain the last valid completed-sprint result and make its period clear.
- Allow users to export the currently selected aggregate/detail data as CSV or PDF. Export fields must follow the same privacy rules as the dashboard.
- Show the data refresh timestamp, source coverage %, unmatched-record counts, and the period covered.

### 4.3 AI maturity scoring (Phase 2 only)

Maturity is assigned separately per project and may change over time. Scoring is evidence-based and system-calculated; a manager cannot override a computed level. If required evidence is absent or incomplete, show **Insufficient evidence** rather than assigning a level.

| Level | Definition and evidence rule |
|---|---|
| 1 - Ad hoc use | AI is used in identified development use cases by individual developers, but use is unstructured, inconsistent, or not aligned to an overall project strategy. No AI use is reported separately as **No evidenced adoption**, not Level 1. |
| 2 - Planned and measured | AI use is systematic and planned; a baseline and measurements exist for qualified feedback, adoption, and reuse. Exact thresholds for these conditions remain to be configured. |
| 3 - Human-in-the-loop scale | More than 50% of eligible SDLC artifacts in the completed reporting period are evidenced as AI-assisted, with human review. Eligible categories are requirements/stories, code, tests, reviews, and release/deployment records. Count unique artifacts, not raw tool events; show category-level rates alongside the overall rate. |
| 4 - End-to-end workflow | Evidence shows an AI-supported workflow spanning requirements through deployment, with human approval gates and linked telemetry across all stages. Exact evidence events and any required frequency threshold remain to be configured. |

The system assigns the highest level whose criteria are fully evidenced. Each level result must include the evidence period, numerator/denominator where applicable, and missing evidence. The maturity trend is shown only for completed periods.

### 4.4 Core delivery and quality metrics (All phases)

These metrics are used in both Phase 1 (project reporting) and Phase 2 (AI adoption value). Definitions are unified across both phases.

| Metric | Definition | Notes |
|---|---|---|
| **Progress versus plan** | Completed story points from the sprint-start commitment divided by story points committed at sprint start, shown per team and sprint | Show scope added/removed after sprint start and carryover separately. If the denominator is zero or unavailable, show N/A. Confirm how changed scope is classified before implementation. |
| **Team throughput** | Sum of completed story points per team per completed sprint | Story points are relative estimates, not actual hours or universally comparable effort. Compare only within the same team using consistent sizing practices. |
| **Size-adjusted cycle time** | Elapsed time from the configured start event to completion divided by story points for completed stories with valid size and timestamps | Confirm start/end events and reporting unit. Show only within-team trends; do not compare normalized values across teams. Lower is faster. |
| **Test line coverage** | Line coverage percentage from the agreed test/CI source for the defined project/release or completed-sprint period | Target: >90%. Source, aggregation period, and coverage semantics are open decisions. Do not treat missing coverage as zero. |
| **Defect leakage** | Unique production defects associated with a release divided by all unique defects associated with the same release | Target: <1%. Include pre-production and production defects in the denominator; deduplicate defects. Show numerator and denominator; show N/A if total defects are zero or unavailable. Confirm release linkage and reporting period. |
| **Technical-debt candidate priority** | Transparent review of recorded impact/risk severity relative to estimated effort/size | Do not calculate an arbitrary numerical ratio from ordinal severity labels. Use a documented matrix or ordering rule after scales and fields are confirmed; show the source evidence and missing fields. |

### 4.5 AI-specific value metrics (Phase 2 only)

| Measure | Initial calculation | Notes |
|---|---|---|
| **Approved AI time saved** | Sum of approved self-reported AI hours saved, linked to stories/features and completed periods | Exclude unapproved or missing estimates; do not treat missing values as zero. |
| **Gross labor value** | Approved AI hours saved × configurable loaded labor rate | Rate and currency are configurable. This is self-reported value, not independently measured causal impact. |
| **Direct AI cost** | Token cost + allocated license cost for the project and period | Token costs can be linked to a story/feature. License allocation is configurable by project/member/period. |
| **Net value** | Gross labor value - direct AI cost | Show inputs and currency. Enable additional cost categories only when supported by data. |
| **ROI** | (Gross labor value - direct AI cost) / direct AI cost × 100% | Display N/A when direct AI cost is zero or unavailable. Show underlying amounts. |

Delivery measures describe observed outcomes and should be displayed separately from monetized, self-reported time savings to avoid double-counting.

### 4.6 Rework and quality measures (Phase 2 only)

- **Rework rate:** unique completed stories/features with at least one qualifying rework signal within 14 calendar days after completion, divided by all eligible completed stories/features in the period.
- Qualifying signals: a Jira item reopened, a linked defect-fix item, or a related code check-in after completion and within 14 days. Repeated check-ins are a signal, not proof of wasted effort; show the signal type and supporting links.
- **Rework volume/effort:** show counts and approved linked hours where available. Do not infer hours from commit counts.
- **Test signals:** display test coverage, defects identified before release, and refactor suggestions as separate measures, not a single composite “test effectiveness” score.
- **Change failure rate:** production deployments that cause a production incident, rollback, or hotfix divided by total production deployments in the period. Confirm this DORA-style definition against the organization’s release data before implementation.
- **Escaped-defect ratio:** defects found after release divided by all defects associated with that release, including pre-release and escaped defects. Show numerator and denominator; avoid double-counting defects.
- Severity breakdowns may be shown if consistently available. Do not silently substitute missing source data with zero.

### 4.7 Baseline comparisons

#### Sprint plan comparison (Phase 1)

- Compare each team's completed work with its sprint-start commitment for each completed sprint.
- Show scope added/removed after sprint start and carryover separately.
- If sprint-start commitment is unavailable, show "Commitment unavailable" and do not calculate or visualize the comparison.

#### Pre-adoption baseline comparison (Phase 2)

- The baseline is a snapshot from before AI adoption began approximately six months ago.
- Compare each project with its own baseline; do not compare teams.
- If suitable pre-adoption data is unavailable, state **Baseline unavailable** and do not calculate or visualize a baseline comparison.
- Show the baseline date/period and data completeness wherever a comparison is shown.
- Baseline comparisons must use the same definitions and project scope as the post-adoption period.

### 4.8 Team comparison and interpretation

- Display each team's story-point metrics independently; never rank teams or sum story points across them.
- Story points are relative sizing estimates within a team, not time spent or actual effort hours.
- Any project roll-up must exclude metrics whose units or aggregation are not mathematically compatible.
- Trend associations between throughput, cycle time, test coverage, and defect leakage are descriptive; do not present correlation as causation.
- Show periods, definitions, scope changes, and data completeness with baseline or trend comparisons.

## 5. Data Sources and Required Fields

| Source | Intended data | Phase | Availability |
|---|---|---|---|
| **Jira** | Project/team mapping, issue keys/types/statuses, sprint assignments, committed and completed scope, story points, completion and transition history, labels or fields identifying technical debt, size, impact/risk severity, issue links, defect associations, release linkage | All | Source identified; project IDs, board IDs, fields, schemas, credentials, and history availability are not yet verified. |
| **Confluence** | Supporting project context or links to documented decisions and debt evidence, if needed | Phase 1 | Source identified; required pages, schemas, and access are not yet verified. |
| **GitHub/Git** | Repository metadata, commit SHA, timestamp, story/feature link, commit message metadata, co-authorship trailers, issue/PR links; source code is not required | All | Source identified; repositories, available metadata, and access are not yet verified. |
| **Spreadsheets** | Any manually maintained planning, sizing, capacity, debt-impact, or release-defect mappings not present in source systems; approved self-reported AI hours saved (Phase 2); staff hours/cost data (Phase 2); project/member/story or feature mapping where available (Phase 2); loaded-rate/cost inputs (Phase 2) | All | Source identified; workbook schema, ownership, and mappings are not yet verified. |
| **CI/test system** | Line coverage results by project/release or sprint; test outcomes; pre-release defects | All | Not configured; considered for future integration. System, fields, and access remain open. |
| **Defect/release source** | Unique pre-production and production defects linked to the same release; production deployments; incidents/rollbacks/hotfixes | All | Actual source system and field availability are not yet verified. |
| **AI-tool telemetry** | User identity for transient record matching; timestamp; tool/model; action or use case; token usage/cost; artifact/story link; available human-review/acceptance events | Phase 2 | The availability of all these fields is an assumption to validate. |

Credentials must be configured through an approved environment or secret manager; they must not be committed or pasted into reports. Source schemas and project mappings must be validated before a metric is presented as available.

Records should be linked using story/feature IDs, user identity during matching, commit messages, co-authorship trailers, and commit SHA where available. Data quality and unmatched-record rates must be reported.

## 6. Privacy, Security, and Governance

- Expose team- and project-level results, not individual productivity views.
- Use user names only transiently for cross-system matching (Phase 2); pseudonymize or remove them after association.
- Do not ingest or display prompts, source code, credentials, or unnecessary personal data.
- Restrict access to authorized team members, product owner, champion, leadership stakeholders, executives, and administrators; authentication and role details remain to be selected.
- Protect API credentials and Excel data using the selected hosting platform’s secret-management controls; never place credentials in source code or exported reports.
- Apply the same privacy rules to exports (CSV/PDF) as to the dashboard.
- Record source, refresh time, reporting period, metric-definition version, exclusions, and data-quality status for auditability.

## 7. Proposed Technical Shape

The implementation should preserve these logical components while technology choices remain open:

1. **Connectors/imports:** Jira, Confluence, GitHub/Git, spreadsheets, CI/test system, defect/release source, and AI telemetry (Phase 2).
2. **Normalization and mapping:** associate records with the project, team, sprint, issue, release, and evidence links; retain team identity only as needed for team-level reporting. Phase 2 adds identity matching to map source records to project, sprint, story/feature, and pseudonymous user identifiers.
3. **Metric layer:** calculate completed-sprint delivery, quality trends, transparent debt-priority evidence, and (Phase 2) AI value metrics, baseline comparisons, maturity evidence, and data-quality status using versioned definitions.
4. **Presentation:** internally hosted interactive single-page web report with accessible charts, tables, metric notes, filters, and CSV/PDF export.

Refresh processing should be repeatable and idempotent. Failed or partial source refreshes must be visible and must not overwrite valid results with zeros or incomplete data.

## 8. Acceptance Criteria

### Phase 1 — Project Reporting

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

### Phase 2 — AI Adoption Value

- The dashboard can select either project and one or more completed sprints; in-progress work is excluded.
- The overview shows portfolio context and separate project results without team ranking.
- Every ROI amount can be traced to approved hours, configured rates, and configured AI costs; missing inputs are visibly excluded.
- ROI is N/A when the direct AI cost denominator is zero or unavailable.
- Pre-adoption baseline comparisons are shown only when valid pre-adoption data exists; otherwise the dashboard clearly reports baseline unavailability.
- Story-point charts include a legend that values are relative and not comparable across projects/teams.
- Rework signals use the agreed 14-day post-completion window and expose their source evidence.
- Quality measures are displayed separately, with metric definitions and numerator/denominator where relevant.
- Maturity is calculated from evidence rules, not manager overrides; missing evidence does not produce a false level.
- Daily refresh time, source coverage, missing mappings, and calculation period are visible.
- Exports contain no individual productivity view or unnecessary personal data.

## 9. Open Decisions and Risks

### Phase 1 — Project Reporting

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

### Phase 2 — AI Adoption Value (Additional decisions)

12. Confirm the pre-adoption baseline date and whether a suitable snapshot/history exists for each project.
13. Identify AI telemetry platform; confirm API/export access and actual field schemas.
14. Provide a sanitized Excel column/schema sample and define how approved AI hours, staff hours, and costs map to projects and work items.
15. Configure loaded labor rates, currency, token pricing, license allocation, and whether enablement/integration costs are in or out of the initial ROI.
16. Confirm the change-failure and escaped-defect definitions against organizational release/incident data.
17. Define objective Level 2 thresholds and the exact evidence events/frequency required for Levels 3 and 4.
18. Confirm the eligible artifact counting and category weighting rules for Level 3 when some artifact sources are missing.
19. Define whether the pre-adoption baseline snapshot is immutable after first load.
