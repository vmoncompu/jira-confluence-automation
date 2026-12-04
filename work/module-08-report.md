# Module 08 Completion Report

## Tracked Files
.vscode/settings.json
PROJECT_IDEAS.md
project_spec.md
work/status-report-template.md
work/weekly_status_automation/weekly_status_report.py

## Spec Commit History
b27ae71 Module 8 check-in

## project_spec.md Contents
# AI Adoption Value Articulation Dashboard

## 1. Purpose

Build an executive-facing dashboard for a value steward to assess whether AI investment in software development is producing measurable delivery and quality benefits. The dashboard will cover two selected agile development projects supported by two teams of approximately 10 people each.

The dashboard must distinguish observed project outcomes from self-reported AI benefits, avoid unsupported causal claims, and avoid ranking teams.

## 2. Goals and Success Measures

- Show AI investment costs and approved, self-reported AI time savings in a transparent ROI view.
- Track normalized delivery throughput and cycle time against a pre-adoption baseline.
- Track rework and quality trends by completed sprint.
- Assign an evidence-based AI maturity level to each project and show its progression over time.
- Make data coverage, metric definitions, and limitations visible to executive readers.
- Refresh source data daily while reporting only completed sprints.

Success means stakeholders can assess the investment and its realized benefits using traceable data and agreed formulas. The dashboard does not claim that AI alone caused a change in delivery or quality outcomes.

## 3. Users and Scope

### Primary users

- Executives and other decision-makers: review portfolio-level value, risks, and trends.
- Value steward: inspect project-level detail, data quality, and metric definitions.
- Data/technical administrator: configure source access, cost assumptions, project mappings, and refresh operations.

### In scope

- Two selected agile software development projects and their associated teams.
- Coding assistants, AI-assisted code review and pull-request automation, test generation, optimization, technical-debt reduction, and AI-assisted defect triage/root-cause analysis.
- A portfolio overview with separate project drill-downs. Project and team results must not be presented as a team ranking.
- Completed sprint reporting, selectable by project and sprint/date range.
- An HTML dashboard with charts, legends, metric notes, and story/feature-level detail where appropriate.

### Out of scope for the initial version

- Individual developer productivity scoring or leaderboards.
- Reporting on in-progress sprints.
- Storing or displaying prompt content or source code.
- Automated recommendations that assert AI caused an outcome.
- A fixed cloud provider, dashboard framework, or database; hosting and technology are not yet selected.

## 4. Functional Requirements

### 4.1 Dashboard views

1. **Executive overview**
   - Portfolio-level summary of configured AI costs, approved time-saved value, net value/ROI, delivery measures, quality/rework measures, and maturity.
   - Show each project separately and provide a portfolio roll-up where aggregation is mathematically meaningful.
   - Do not rank teams or imply that story-point estimates are comparable between teams.
2. **Project detail**
   - Completed-sprint trends for delivery, rework, quality, costs, and maturity.
   - Drill-down to story/feature-level evidence and data coverage, without exposing individual productivity measures.
3. **Metric help**
   - Explain formulas, units, source data, missing-data behavior, and comparison limits.
   - Every graph using story points must state that sizing is relative and comparisons are within a project/team only.

### 4.2 Filters and reporting behavior

- Filter by project and completed sprint or a range of completed sprints.
- Refresh source data daily.
- Exclude in-progress sprint work from dashboard calculations and visualizations.
- Allow users to export the currently selected aggregate/detail data as CSV. Export fields must follow the same privacy rules as the dashboard.
- Show the data refresh timestamp and the period covered.

### 4.3 AI maturity scoring

Maturity is assigned separately per project and may change over time. Scoring is evidence-based and system-calculated; a manager cannot override a computed level. If required evidence is absent or incomplete, show **Insufficient evidence** rather than assigning a level.

| Level | Definition and evidence rule |
|---|---|
| 1 - Ad hoc use | AI is used in identified development use cases by individual developers, but use is unstructured, inconsistent, or not aligned to an overall project strategy. No AI use is reported separately as **No evidenced adoption**, not Level 1. |
| 2 - Planned and measured | AI use is systematic and planned; a baseline and measurements exist for qualified feedback, adoption, and reuse. Exact thresholds for these conditions remain to be configured. |
| 3 - Human-in-the-loop scale | More than 50% of eligible SDLC artifacts in the completed reporting period are evidenced as AI-assisted, with human review. Eligible categories are requirements/stories, code, tests, reviews, and release/deployment records. Count unique artifacts, not raw tool events; show category-level rates alongside the overall rate. |
| 4 - End-to-end workflow | Evidence shows an AI-supported workflow spanning requirements through deployment, with human approval gates and linked telemetry across all stages. Exact evidence events and any required frequency threshold remain to be configured. |

The system assigns the highest level whose criteria are fully evidenced. Each level result must include the evidence period, numerator/denominator where applicable, and missing evidence. The maturity trend is shown only for completed periods.

### 4.4 Value and delivery measures

| Measure | Initial calculation | Notes |
|---|---|---|
| Approved AI time saved | Sum of approved self-reported AI hours saved, linked to stories/features and completed periods | Exclude unapproved or missing estimates; do not treat missing values as zero. |
| Gross labor value | Approved AI hours saved × configurable loaded labor rate | Rate and currency are configurable. This is self-reported value, not independently measured causal impact. |
| Direct AI cost | Token cost + allocated license cost for the project and period | Token costs can be linked to a story/feature. License allocation is configurable by project/member/period. |
| Net value | Gross labor value - direct AI cost | Show inputs and currency. Enable additional cost categories only when supported by data. |
| ROI | (Gross labor value - direct AI cost) / direct AI cost × 100% | Display N/A when direct AI cost is zero or unavailable. Show underlying amounts. |
| Normalized throughput | Completed story points / available developer-weeks | Calculate within each project. Available capacity must come from approved hours/capacity data; if unavailable, show the metric as unavailable rather than infer capacity. |
| Size-adjusted cycle time | Elapsed days from the configured Jira start transition to completion / story points | Lower is faster. Show only completed stories with valid sizing and timestamps. Do not compare story-point-normalized values across teams/projects. |

Delivery measures describe observed outcomes and should be displayed separately from monetized, self-reported time savings to avoid double-counting. Baseline comparisons must use the same definitions and project scope as the post-adoption period.

### 4.5 Rework and quality measures

- **Rework rate:** unique completed stories/features with at least one qualifying rework signal within 14 calendar days after completion, divided by all eligible completed stories/features in the period.
- Qualifying signals: a Jira item reopened, a linked defect-fix item, or a related code check-in after completion and within 14 days. Repeated check-ins are a signal, not proof of wasted effort; show the signal type and supporting links.
- **Rework volume/effort:** show counts and approved linked hours where available. Do not infer hours from commit counts.
- **Test signals:** display test coverage, defects identified before release, and refactor suggestions as separate measures, not a single composite “test effectiveness” score.
- **Change failure rate:** production deployments that cause a production incident, rollback, or hotfix divided by total production deployments in the period. Confirm this DORA-style definition against the organization’s release data before implementation.
- **Escaped-defect ratio:** defects found after release divided by all defects associated with that release, including pre-release and escaped defects. Show numerator and denominator; avoid double-counting defects.
- Severity breakdowns may be shown if consistently available. Do not silently substitute missing source data with zero.

### 4.6 Baseline comparison

- The baseline is a snapshot from before AI adoption began approximately six months ago.
- Compare each project with its own baseline; do not compare teams.
- If suitable pre-adoption data is unavailable, state **Baseline unavailable** and do not calculate or visualize a baseline comparison.
- Show the baseline date/period and data completeness wherever a comparison is shown.

## 5. Data Sources and Required Fields

| Source | Required data |
|---|---|
| Jira | Project and story/feature IDs; issue type; story points; sprint; status and transition history; completion/reopen dates; linked defects; release association; relevant labels; and fields needed to identify completed work. |
| Git | Repository, commit SHA, timestamp, story/feature link, commit message metadata, and co-authorship trailers. Commit content is not required. |
| AI-tool telemetry | User identity for transient record matching; timestamp; tool/model; action or use case; token usage/cost; artifact/story link; and available human-review/acceptance events. The availability of all these fields is an assumption to validate. |
| Excel workbook | Approved self-reported AI hours saved; staff hours/cost data; project/member/story or feature mapping where available; and any loaded-rate/cost inputs. Missing or unapproved time-saved values are excluded from ROI. |
| CI/CD, test, and release data | Coverage, test outcomes, pre-release defects, production deployments, incidents/rollbacks/hotfixes, and release-to-defect associations. The actual systems and available fields are not yet identified. |

Records should be linked using story/feature IDs, user identity during matching, commit messages, co-authorship trailers, and commit SHA where available. Data quality and unmatched-record rates must be reported.

## 6. Privacy, Security, and Governance

- Use user names only transiently for cross-system matching; pseudonymize or remove them after association.
- Dashboard and exports expose project/story/feature-level results, not individual productivity.
- Do not ingest prompts, source code, or unnecessary personal data.
- Restrict dashboard access to authorized executives, decision-makers, and administrators. Authentication/SSO and hosting controls remain to be selected.
- Protect API credentials and Excel data using the selected hosting platform’s secret-management controls; never place credentials in source code or exported reports.
- Record data source, refresh time, metric-definition version, and any exclusions for auditability.

## 7. Proposed Technical Shape

Technology and hosting are undecided. The implementation should preserve these logical components:

1. **Connectors/imports:** Jira, Git, AI telemetry, Excel, and required CI/CD or release data.
2. **Normalization and identity matching:** map source records to project, sprint, story/feature, and pseudonymous user identifiers.
3. **Metric layer:** calculate completed-period metrics, baseline comparisons, maturity evidence, and data-quality status using versioned definitions.
4. **Presentation:** an internally hosted HTML dashboard with portfolio and project views, accessible charts, visible legends, and CSV export.

Daily processing should be repeatable and idempotent. A failed or partial source refresh must be visible and must not overwrite valid prior results with zeros or incomplete data.

## 8. Acceptance Criteria

- The dashboard can select either project and one or more completed sprints; in-progress work is excluded.
- The overview shows portfolio context and separate project results without team ranking.
- Every ROI amount can be traced to approved hours, configured rates, and configured AI costs; missing inputs are visibly excluded.
- ROI is N/A when the direct AI cost denominator is zero or unavailable.
- Baseline comparisons are shown only when valid pre-adoption data exists; otherwise the dashboard clearly reports baseline unavailability.
- Story-point charts include a legend that values are relative and not comparable across projects/teams.
- Rework signals use the agreed 14-day post-completion window and expose their source evidence.
- Quality measures are displayed separately, with metric definitions and numerator/denominator where relevant.
- Maturity is calculated from evidence rules, not manager overrides; missing evidence does not produce a false level.
- Daily refresh time, source coverage, missing mappings, and calculation period are visible.
- Exports contain no individual productivity view or unnecessary personal data.

## 9. Assumptions and Open Decisions

1. Confirm the pre-adoption baseline date and whether a suitable snapshot/history exists for each project.
2. Identify Jira, Git, AI telemetry, CI/CD, test, and release platforms; confirm API/export access and actual field schemas.
3. Provide a sanitized Excel column/schema sample and define how approved hours, staff hours, and costs map to projects and work items.
4. Configure loaded labor rates, currency, token pricing, license allocation, and whether enablement/integration costs are in or out of the initial ROI.
5. Confirm Jira transitions that define cycle-time start and completion, story-point field, sprint calendar, and available-capacity source.
6. Confirm the change-failure and escaped-defect definitions against organizational release/incident data.
7. Define objective Level 2 thresholds and the exact evidence events/frequency required for Levels 3 and 4.
8. Confirm the eligible artifact counting and category weighting rules for Level 3 when some artifact sources are missing.
9. Select hosting, implementation framework, database/storage, SSO/access roles, and data-retention policy.
10. Define refresh failure notification, operational ownership, availability target, and whether the baseline snapshot is immutable.
