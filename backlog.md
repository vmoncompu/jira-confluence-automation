# AI Adoption Value Articulation Dashboard — Implementation Backlog

**Spec:** [project_spec.md](./project_spec.md)  
**Phasing:** MVP-first — all phases are scoped to the MVP, followed by a second pass for the full feature set.  
**Task granularity:** Story-level (roughly 1–2 days each).

---

## Decisions Made

Record important choices here as they are confirmed. Each entry should include the decision, the rationale, the date, and who made it. This section is the source of truth for choices that resolve an Open Decision (OD) or shape a phase.

| ID | Decision | Rationale | Date | Owner |
|---|---|---|---|---|
| D-01 | Backlog phasing: MVP-first | Deliver the five core executive-facing features first; defer drill-down, CSV export, and CI/CD to a second pass | 2026-12-04 | — |
| D-02 | Task granularity: story-level (~1–2 days) | Provides enough detail to plan sprints without over-specifying implementation before tech stack is chosen | 2026-12-04 | — |
| D-03 | Include tech-selection tasks in Phase 1 | Stack is undecided; selection tasks ensure ADR is recorded before any implementation begins | 2026-12-04 | — |
| D-04 | Confirmed data sources for MVP: Jira, Git, AI telemetry, Excel | CI/CD system is not yet identified; excluded from MVP scope | 2026-12-04 | — |
| D-05 | Baseline data status: needs confirmation | Pre-adoption data availability is unverified; a Phase 1 task gates the baseline comparison work in Phase 2c | 2026-12-04 | — |
| D-06 | MVP features: ROI view, delivery metrics, quality/rework, maturity scoring, executive overview | Project drill-down and CSV export deferred to post-MVP | 2026-12-04 | — |

> **How to use this section:** When an Open Decision (see the OD table at the bottom) is resolved, add a row here and update the OD table status. When a significant implementation choice is made during development (e.g. database selected, auth provider chosen), record it here rather than leaving it implicit in commit history.

---

## MVP Scope

The MVP delivers the five must-have features for the first usable release:

| # | Feature |
|---|---------|
| M1 | ROI / cost view (approved savings, AI cost, net value) |
| M2 | Delivery metrics (throughput, cycle time vs baseline) |
| M3 | Quality & rework trends |
| M4 | AI maturity scoring (Levels 1–4) |
| M5 | Executive portfolio overview |

Post-MVP features (project drill-down, CSV export, CI/CD integration, daily refresh pipeline) are listed in a separate section at the end.

---

## Phase 1 — Setup

### Technology Selection

- [ ] Evaluate and select dashboard/UI framework (e.g. plain HTML+JS, Plotly Dash, Streamlit, Observable, or similar) — document trade-offs against spec constraints (no fixed framework, internally hosted)
- [ ] Evaluate and select backend language and runtime (e.g. Python, Node.js) — confirm compatibility with chosen UI framework
- [ ] Evaluate and select storage layer (e.g. SQLite, PostgreSQL, DuckDB) — consider daily-refresh idempotency requirement from §7
- [ ] Evaluate and select hosting platform — confirm it supports secret management for API credentials (§6), SSO/access control, and internal access only
- [ ] Document selected tech stack and rationale in an ADR (Architecture Decision Record)

### Project Scaffolding

- [ ] Create repository structure: `connectors/`, `metrics/`, `dashboard/`, `tests/`, `docs/`
- [ ] Add `.gitignore`, `README.md`, and a dependency manifest (e.g. `requirements.txt` or `pyproject.toml`)
- [ ] Configure secret management: define environment variable names for all credentials; add `.env.example`; confirm no secrets in source control (§6)
- [ ] Set up local development environment with a reproducible install step (e.g. `make install` or `uv sync`)
- [ ] Configure a linter and formatter (e.g. Ruff, Black) and a CI check that runs on every pull request

### Data Source Access

- [ ] Obtain and validate Jira API credentials (read scope: boards, sprints, issues, transitions, sprint capacity) — document required permissions
- [ ] Obtain and validate Git repository access (read scope: commits, metadata, co-authorship trailers) — document token scope
- [ ] Obtain and validate AI telemetry API access — confirm available fields: user identity, timestamp, tool/model, action, token usage/cost, artifact/story link, human-review events (§5); note gaps as assumptions
- [ ] Confirm Excel workbook schema: approved AI hours saved, staff hours/cost, project/member/story mappings, loaded labor rate — obtain a sanitized sample (assumption §9.3)
- [ ] Confirm baseline snapshot: verify pre-adoption data exists for each project, covering delivery metrics and quality measures going back ≥ 6 months (§4.6); if unavailable, record as a risk and plan the "Baseline unavailable" display path

---

## Phase 2 — Core Features (MVP)

### 2a — Data Connectors

- [ ] Implement Jira connector: paginated sprint list (active/closed/future), sprint issues with fields `summary`, `status`, `story_points`, `transition_history`, `completion_date`, `reopen_date`, `linked_defects`, `release_association`, `labels`, `duedate` (§5)
- [ ] Implement Jira issue-transition history parser: extract cycle-time start transition and completion transition per issue; make transition names configurable (assumption §9.5)
- [ ] Implement Git connector: fetch commits with `sha`, `timestamp`, `author`, `co-authorship trailers`, and `story/feature link` from commit message; no code/diff content (§5, §6)
- [ ] Implement AI telemetry connector: fetch per-use-case events, map to story/feature IDs and pseudonymous user IDs; note which fields are unavailable (§5)
- [ ] Implement Excel ingestion: parse approved AI hours saved, staff hours, cost inputs, and project/story mappings; validate required columns; reject unapproved or missing time-saved values without treating them as zero (§4.4)
- [ ] Implement identity matching: join Jira user, Git author, and telemetry user transiently by identity; pseudonymize after association; expose only project/story-level results (§6)

### 2b — Normalization and Storage

- [ ] Design and create the storage schema: projects, sprints, issues, commits, telemetry events, excel rows, identity map, baseline snapshot, data-quality log
- [ ] Implement the normalization layer: map all source records to `(project_id, sprint_id, story_id, pseudonymous_user_id)` keys
- [ ] Implement the baseline snapshot loader: ingest pre-adoption data into a separate baseline table; mark it as immutable after first load (assumption §9.10)
- [ ] Implement data-quality tracking: record unmatched records, missing fields, and source-refresh timestamps per connector run; surface rates in the dashboard (§5, §4.2)
- [ ] Implement idempotent daily-refresh runner: re-running must not overwrite valid prior results with zeros or incomplete data; a failed partial refresh must be visible (§7)

### 2c — Metric Layer (MVP)

- [ ] Implement **approved AI time saved**: sum approved self-reported hours per project/period; exclude unapproved or missing values; never treat missing as zero (§4.4)
- [ ] Implement **gross labor value**: approved hours × configurable loaded labor rate; make rate and currency configurable per project (§4.4)
- [ ] Implement **direct AI cost**: token cost (from telemetry) + allocated license cost (from Excel); make license allocation configurable by project/member/period (§4.4)
- [ ] Implement **net value** and **ROI**: net = gross labor value − direct AI cost; ROI = (net / direct AI cost) × 100%; return N/A when denominator is zero or unavailable; always show input amounts alongside the result (§4.4)
- [ ] Implement **normalized throughput**: completed story points ÷ available developer-weeks; require approved capacity data; show metric as unavailable if capacity data is absent (§4.4)
- [ ] Implement **size-adjusted cycle time**: elapsed days (start transition → completion) ÷ story points; include only completed stories with valid sizing and timestamps; never compare across projects (§4.4)
- [ ] Implement **baseline comparison**: compare each project's post-adoption metrics against its own baseline using identical definitions; show baseline date and data completeness; display "Baseline unavailable" and suppress the comparison chart if baseline data is absent (§4.6)
- [ ] Implement **rework rate**: unique completed stories/features with ≥ 1 qualifying signal within 14 calendar days after completion ÷ all eligible completed stories/features; qualifying signals: Jira reopen, linked defect-fix item, related commit after completion within 14 days (§4.5)
- [ ] Implement **rework volume/effort**: counts + approved linked hours where available; never infer hours from commit counts (§4.5)
- [ ] Implement **test signals**: expose test coverage, pre-release defects, and refactor suggestions as separate measures — not a composite score (§4.5)
- [ ] Implement **AI maturity scoring** — Level 1 (Ad hoc): detect any AI use in identified use cases but no structured plan; return "No evidenced adoption" when zero evidence exists (§4.3)
- [ ] Implement **AI maturity scoring** — Level 2 (Planned and measured): confirm systematic use, baseline, and measurements exist; use configurable thresholds once defined (assumption §9.7)
- [ ] Implement **AI maturity scoring** — Level 3 (Human-in-the-loop scale): count unique eligible SDLC artifacts per category (requirements/stories, code, tests, reviews, release records); check >50% AI-assisted with human review; show category-level rates (§4.3)
- [ ] Implement **AI maturity scoring** — Level 4 (End-to-end workflow): detect evidence spanning requirements through deployment with approval gates; use configurable evidence events once defined (assumption §9.7, §9.8)
- [ ] Implement maturity evidence record: for each level result include evidence period, numerator/denominator where applicable, and missing evidence items; return "Insufficient evidence" if required evidence is absent (§4.3)
- [ ] Implement the metric versioning scheme: tag each metric result with the definition version used; store alongside results for auditability (§6)

### 2d — Executive Overview (MVP)

- [ ] Build portfolio-level summary panel: show each project separately with AI cost, approved savings, net value, ROI, normalized throughput, cycle time, rework rate, and maturity level (§4.1)
- [ ] Build portfolio roll-up: aggregate only mathematically meaningful metrics (cost sums, counts); exclude story-point comparisons across projects; add a visible legend that story points are relative and not comparable across teams (§4.1, §4.3)
- [ ] Add sprint/date range filter: allow selection of one or more completed sprints per project; exclude in-progress sprint work from all calculations (§4.2)
- [ ] Add metric-help panel: for every displayed metric show formula, units, source data, missing-data behavior, and comparison limits; link from chart labels (§4.1)
- [ ] Add data-coverage panel: show refresh timestamp, source coverage %, unmatched-record counts, and the period covered (§4.2)

---

## Phase 3 — Integration

- [ ] Wire all connectors into the daily-refresh runner: define execution order, dependency between steps, and partial-failure behavior
- [ ] Implement configuration UI or config file for administrators: source URLs, API credentials (via env/secrets), cost assumptions (labor rate, currency, token pricing, license allocation), project/member mappings, Jira transition names, sprint capacity source (§4.4, assumption §9.4–9.5)
- [ ] Integrate maturity scoring into the refresh pipeline: run after connector + normalization steps complete for the period
- [ ] Integrate the baseline snapshot: load once at first run; prevent overwrite on subsequent runs; show baseline period alongside comparison charts
- [ ] Implement access control: restrict dashboard to authorized roles (executive, value steward, administrator); integrate with the selected SSO/auth system (§6, assumption §9.9)
- [ ] Add operational logging: record refresh start/end, per-connector record counts, error types, and metric calculation period to a queryable log (§6)
- [ ] Validate end-to-end data flow with real (or realistic sanitized) data: Jira → normalization → metric layer → dashboard for one project, one completed sprint

---

## Phase 4 — Testing

- [ ] Write unit tests for each metric calculation (ROI, throughput, cycle time, rework rate, maturity levels) with edge cases: missing inputs, zero denominator, no baseline, no evidence
- [ ] Write unit tests for each connector's field mapping and identity-matching logic
- [ ] Write unit tests for the `markdown_to_storage` / output-formatting utilities
- [ ] Write integration tests for the full refresh pipeline using stubbed/mocked API responses
- [ ] Write acceptance tests covering each §8 acceptance criterion (baseline unavailable path, ROI N/A, story-point legend presence, rework 14-day window, maturity override prevention, missing evidence → no false level)
- [ ] Test privacy rules: verify no individual productivity data appears in dashboard output or exports (§6)
- [ ] Test idempotency: run the refresh pipeline twice on the same date; assert stored results are identical and no duplicates are created
- [ ] Test partial-failure visibility: simulate a connector failure mid-run; assert prior valid results are intact and the failure is surfaced

---

## Phase 5 — Documentation

- [ ] Write user-facing metric definitions: formulas, units, source data, comparison limits, and missing-data behavior for every metric — suitable for the in-dashboard metric-help panel (§4.1)
- [ ] Write administrator setup guide: environment variables, secret management, source configuration, first-run baseline load, and daily-refresh scheduling
- [ ] Write a data dictionary: all storage schema tables and fields, with source, transform logic, and privacy classification
- [ ] Write the open-decisions register: document the nine open decisions from §9 (baseline date, Jira field confirmations, Excel schema, cost configuration, change-failure definition, maturity thresholds, artifact-counting rules, hosting/SSO, refresh-failure ownership) with status and owner
- [ ] Write a known-limitations and assumptions page for executive readers: what the dashboard does not assert, what is self-reported, and what baselines are based on
- [ ] Add inline docstrings to all public functions in the metric layer and connectors

---

## Post-MVP Backlog

These items are out of scope for the MVP but should be planned for the next release.

### Project Drill-Down View
- [ ] Build project detail view: completed-sprint trends for delivery, rework, quality, costs, and maturity (§4.1)
- [ ] Add story/feature-level evidence panel: show per-story signals without individual productivity measures (§4.1)

### CSV Export
- [ ] Implement CSV export for the currently selected aggregate and detail data (§4.2)
- [ ] Validate export fields: no individual productivity data, no unnecessary personal data (§6)

### CI/CD and Release Integration
- [ ] Identify CI/CD, test, and release platforms; confirm available fields (assumption §9.2)
- [ ] Implement CI/CD connector: coverage, test outcomes, pre-release defects, production deployments, incidents/rollbacks/hotfixes, release-to-defect associations (§5)
- [ ] Implement **change failure rate**: production deployments causing incident/rollback/hotfix ÷ total deployments; confirm DORA definition against org release data (§4.5, assumption §9.6)
- [ ] Implement **escaped-defect ratio**: post-release defects ÷ all defects for that release; show numerator and denominator; avoid double-counting (§4.5)

### Full Daily Refresh Automation
- [ ] Add scheduled execution (cron / cloud scheduler) with alerting on failure (§4.2, assumption §9.10)
- [ ] Add refresh-failure notification to the operational owner (assumption §9.10)

---

## Open Decisions (from spec §9)

Track these before or during Phase 3 — each blocks or constrains at least one task above.

| # | Decision | Blocks |
|---|---|---|
| OD-1 | Confirm pre-adoption baseline date and data availability per project | Phase 2b (baseline loader), Phase 2c (baseline comparison) |
| OD-2 | Identify all data source platforms; confirm API/export access and field schemas | Phase 2a (connectors) |
| OD-3 | Provide sanitized Excel column/schema sample; confirm approved hours and cost mappings | Phase 2a (Excel connector) |
| OD-4 | Configure labor rates, currency, token pricing, license allocation, and cost scope | Phase 2c (ROI metrics) |
| OD-5 | Confirm Jira transition names, story-point field, sprint calendar, and capacity source | Phase 2a (Jira connector), Phase 2c (cycle time) |
| OD-6 | Confirm change-failure and escaped-defect definitions | Post-MVP (CI/CD connector) |
| OD-7 | Define Level 2 thresholds and Level 3–4 evidence events/frequency | Phase 2c (maturity scoring) |
| OD-8 | Confirm eligible artifact categories and counting rules for Level 3 when sources are partial | Phase 2c (maturity scoring) |
| OD-9 | Select hosting, framework, database, SSO/roles, and data-retention policy | Phase 1 (tech selection) |
| OD-10 | Define refresh-failure notification, operational ownership, and baseline immutability | Phase 3 (integration), Post-MVP (scheduling) |

---
---

# Project Reporting Dashboard — Implementation Backlog

**Spec:** [project_reporting_dashboard_spec.md](./project_reporting_dashboard_spec.md)  
**Phasing:** Minimal MVP-first — one team, one completed sprint, basic metrics with graceful degradation for missing data.  
**Task granularity:** Story-level (roughly 1–2 days each).  
**Tech stack:** Selected before Phase 1 begins; documented in ADR.

---

## Decisions Made

Record important choices here as they are confirmed. Each entry should include the decision, the rationale, the date, and who made it.

| ID | Decision | Rationale | Date | Owner |
|---|---|---|---|---|
| D-01 | MVP scope: minimal single-team snapshot | Deliver fastest path to value: one team, one completed sprint, basic metrics; expand to two teams and trends in post-MVP | 2026-12-06 | — |
| D-02 | Tech stack selection before Phase 1 | Framework, database, and hosting must be chosen and documented in ADR before scaffolding begins | 2026-12-06 | — |
| D-03 | Data decisions resolved in parallel with Phase 2 | Connector stubs can be built while Jira schemas, debt fields, and cycle-time events are confirmed incrementally | 2026-12-06 | — |
| D-04 | Debt prioritization: manual impact/effort matrix | Transparent matrix after fields are confirmed; no arbitrary numerical ratios on ordinal scales | 2026-12-06 | — |
| D-05 | CSV/PDF export in MVP | Required for first release; executives need exportable reports | 2026-12-06 | — |
| D-06 | Comprehensive testing approach | Unit + integration + acceptance tests for all metrics; critical for data quality and trust | 2026-12-06 | — |
| D-07 | Graceful degradation for missing historical data | Build "insufficient history" display paths; never show zeros for unavailable data | 2026-12-06 | — |

> **How to use this section:** When an Open Decision (see the OD table at the bottom) is resolved, add a row here and update the OD table status. When a significant implementation choice is made during development, record it here.

---

## MVP Scope

The MVP delivers a minimal viable dashboard for one team and one completed sprint:

| # | Feature |
|---|---------|
| M1 | Project overview (latest completed sprint, reporting period, data refresh time) |
| M2 | Single-team sprint snapshot (planned vs completed, throughput, cycle time) |
| M3 | Quality snapshot (line coverage vs >90% target, defect leakage vs <1% target) |
| M4 | Technical-debt candidates (list with size, impact/risk, evidence, transparent matrix) |
| M5 | Metric help and data quality (formulas, sources, missing-data handling) |
| M6 | CSV/PDF export (preserves privacy rules and metric caveats) |

Post-MVP features (second team, multi-sprint trends, project-level aggregation, filters, CI/test integration, automated refresh) are listed in a separate section at the end.

---

## Phase 0 — Pre-Setup (Technology Selection)

**Complete before Phase 1 begins.** Document all selections in an ADR.

- [ ] Evaluate and select dashboard/UI framework (e.g. React + Recharts, Plotly Dash, Streamlit, Observable, plain HTML+D3) — document trade-offs against spec constraints (interactive single-page web app, internally hosted, chart + table views, CSV/PDF export)
- [ ] Evaluate and select backend language and runtime (e.g. Python, Node.js, Go) — confirm compatibility with chosen UI framework and data sources
- [ ] Evaluate and select storage layer (e.g. SQLite, PostgreSQL, DuckDB) — consider weekly-refresh idempotency requirement from §7
- [ ] Evaluate and select hosting platform — confirm it supports secret management for API credentials (§6), SSO/access control, internal access only, and PDF generation
- [ ] Evaluate and select PDF generation approach (e.g. headless browser, server-side rendering, client-side print-to-PDF) — confirm compatibility with chosen framework
- [ ] Document selected tech stack and rationale in an ADR (Architecture Decision Record) — include rejected alternatives and trade-offs

---

## Phase 1 — Setup

### Project Scaffolding

- [ ] Create repository structure: `connectors/`, `metrics/`, `dashboard/`, `tests/`, `docs/`, `config/`
- [ ] Add `.gitignore`, `README.md`, and a dependency manifest (e.g. `requirements.txt`, `pyproject.toml`, `package.json`)
- [ ] Configure secret management: define environment variable names for all credentials; add `.env.example` with placeholder values; confirm no secrets in source control (§6)
- [ ] Set up local development environment with a reproducible install step (e.g. `make install`, `npm install`, `uv sync`)
- [ ] Configure a linter and formatter (e.g. Ruff + Black for Python, ESLint + Prettier for JS) and a pre-commit hook or CI check that runs on every pull request
- [ ] Set up a test runner (e.g. pytest, Jest, Vitest) with coverage reporting

### Initial Configuration Schema

- [ ] Define configuration file schema: project/team mappings, Jira board IDs, sprint calendars, cycle-time event names, debt field IDs, labor rate, currency, token pricing (§4.3, §9)
- [ ] Implement configuration loader: read from file or environment variables; validate required fields; fail fast with clear error messages for missing/invalid config
- [ ] Add configuration validation tests: missing required fields, invalid types, malformed URLs

---

## Phase 2 — Core Features (Minimal MVP)

### 2a — Data Source Access and Schema Confirmation

**Resolve in parallel with connector implementation.** Each connector task has a corresponding schema-confirmation prerequisite.

- [ ] **[PREREQUISITE]** Obtain and validate Jira API credentials (read scope: boards, sprints, issues, transitions) — document required permissions
- [ ] **[PREREQUISITE]** Confirm Jira project key, board ID, and team-to-board mapping for the MVP team (§9.1)
- [ ] **[PREREQUISITE]** Confirm Jira sprint calendar: sprint start/end dates, sprint boundaries, and whether sprints are shared or team-specific (§9.1)
- [ ] **[PREREQUISITE]** Confirm Jira field IDs and names: story points, status, sprint assignment, completion date, transition history, labels/custom fields for technical debt, estimated size, impact/risk severity (§9.2, §9.3)
- [ ] **[PREREQUISITE]** Confirm cycle-time start/end events: which Jira transition names mark the start (e.g. "In Progress") and completion (e.g. "Done") of cycle time; confirm timezone handling (§9.6)
- [ ] **[PREREQUISITE]** Confirm sprint-start commitment availability: is committed scope recorded at sprint start, or must it be inferred from sprint-start snapshots? How are scope additions/removals/carryover represented? (§9.5)
- [ ] **[PREREQUISITE]** Confirm technical-debt identification: which Jira labels, issue types, or custom field values identify debt items? What are the valid values and scales for estimated size and impact/risk severity? (§9.3)
- [ ] **[PREREQUISITE]** Confirm defect/release linkage: which Jira fields link defects to releases? How are pre-production vs production defects distinguished? How are duplicates identified? (§9.8)
- [ ] **[PREREQUISITE]** Confirm test coverage source: is CI/test data available? If so, which system, API, and fields? If not, document as unavailable and plan the "Coverage unavailable" display path (§9.7)
- [ ] **[PREREQUISITE]** Obtain and validate GitHub/Git repository access (read scope: commits, metadata, issue/PR links) — document token scope and required permissions
- [ ] **[PREREQUISITE]** Confirm spreadsheet schema (if used): which workbooks, sheets, columns for manual planning, sizing, capacity, debt-impact, or release-defect mappings? Obtain a sanitized sample (§9.2)

### 2b — Data Connectors (Minimal MVP)

- [ ] Implement Jira connector: paginated sprint list for the MVP team's board (active/closed/future sprints)
- [ ] Implement Jira sprint-issues fetcher: for a given sprint, fetch all issues with fields `key`, `summary`, `status`, `story_points`, `sprint_assignment`, `completion_date`, `transition_history` (§5)
- [ ] Implement Jira transition-history parser: extract cycle-time start transition and completion transition per issue; make transition names configurable; handle missing/incomplete history gracefully (§9.6)
- [ ] Implement Jira sprint-commitment fetcher: retrieve sprint-start committed scope (if available) or document as unavailable and plan the "Commitment unavailable" display path (§9.5)
- [ ] Implement Jira technical-debt fetcher: filter issues by configured labels/fields; extract `key`, `summary`, `estimated_size`, `impact_risk_severity`, `status`, `description`; handle missing fields gracefully (§9.3)
- [ ] Implement Jira defect fetcher: filter issues by configured defect type/labels; extract `key`, `release_association`, `production_flag`, `created_date`, `duplicate_link`; handle missing release linkage gracefully (§9.8)
- [ ] Implement GitHub/Git connector (optional for MVP): fetch commits with `sha`, `timestamp`, `author`, `message`, `issue/PR link`; no code/diff content (§5, §6)
- [ ] Implement spreadsheet ingestion (if used): parse configured workbook/sheet; validate required columns; reject missing/malformed data with clear error messages (§9.2)
- [ ] Implement data-quality tracking: record unmatched records, missing fields, and source-refresh timestamps per connector run; surface rates in the dashboard (§5, §4.2)

### 2c — Normalization and Storage

- [ ] Design and create the storage schema: `projects`, `teams`, `sprints`, `issues`, `transitions`, `debt_candidates`, `defects`, `commits` (if used), `data_quality_log`, `refresh_metadata`
- [ ] Implement the normalization layer: map all source records to `(project_id, team_id, sprint_id, issue_key)` keys; preserve source IDs for traceability
- [ ] Implement idempotent weekly-refresh runner: re-running must not overwrite valid prior results with zeros or incomplete data; a failed partial refresh must be visible and must not corrupt existing data (§7)
- [ ] Implement refresh-metadata tracking: record refresh start/end timestamps, source coverage %, unmatched-record counts, and per-connector success/failure status (§4.2)
- [ ] Add storage schema migration support: version the schema; provide a migration path for future schema changes

### 2d — Metric Layer (Minimal MVP)

- [ ] Implement **progress versus plan**: completed story points ÷ committed story points at sprint start; show scope added/removed after sprint start and carryover separately; return N/A if denominator is zero or unavailable; always show numerator and denominator (§4.3)
- [ ] Implement **team throughput**: sum of completed story points for the team in the completed sprint; include only completed issues with valid story-point values (§4.3)
- [ ] Implement **size-adjusted cycle time**: elapsed days (start transition → completion) ÷ story points; include only completed stories with valid sizing and timestamps; return N/A for issues with missing data; show only within-team results (§4.3)
- [ ] Implement **test line coverage**: line coverage percentage from the configured CI/test source for the completed sprint; compare with >90% target; return "Coverage unavailable" if source is not configured; never treat missing coverage as zero (§4.3)
- [ ] Implement **defect leakage**: unique production defects for the release ÷ all unique defects for the same release; compare with <1% target; show numerator and denominator; return N/A if denominator is zero or unavailable; deduplicate defects (§4.3)
- [ ] Implement **technical-debt candidate list**: extract debt issues with `key`, `summary`, `estimated_size`, `impact_risk_severity`, `status`, `description`; show missing fields explicitly; do not filter out incomplete records (§4.1)
- [ ] Implement **debt prioritization matrix**: transparent impact/effort matrix using configured severity and size scales; rank candidates only when required fields are present and interpretable; label rankings as decision support for human review (§4.1, §9.4)
- [ ] Implement metric versioning: tag each metric result with the definition version used; store alongside results for auditability (§6)
- [ ] Implement graceful degradation: for every metric, define and implement the "unavailable" or "insufficient data" display path; never show zeros for missing data (§4.2)

### 2e — Dashboard Views (Minimal MVP)

- [ ] Build **project overview panel**: show latest completed sprint, reporting period, data refresh time, and data completeness (§4.1)
- [ ] Build **team sprint snapshot panel**: show planned vs completed work, throughput, and cycle time for the MVP team's latest completed sprint; use a table for values and a simple bar/column chart for planned vs completed (§4.1)
- [ ] Build **quality snapshot panel**: show line coverage and defect leakage for the latest completed sprint; display target lines (>90% coverage, <1% leakage), numerators/denominators, and "unavailable" states (§4.1)
- [ ] Build **technical-debt candidates panel**: list debt issues with `key` (linked to Jira), `summary`, `estimated_size`, `impact_risk_severity`, `status`, and priority rank; show missing fields explicitly; sort by priority rank (§4.1)
- [ ] Build **metric help panel**: for every displayed metric show formula, units, source data, missing-data behavior, and comparison limits; link from chart/table labels (§4.1)
- [ ] Build **data quality panel**: show refresh timestamp, source coverage %, unmatched-record counts, and the period covered; surface connector failures and missing fields (§4.2)
- [ ] Add responsive layout: ensure dashboard is usable on desktop and tablet screens; mobile support is optional for MVP

### 2f — Export Functionality (MVP)

- [ ] Implement CSV export: export the currently displayed data (project overview, team snapshot, quality snapshot, debt candidates) to a CSV file; preserve metric caveats and missing-data labels in a header or separate metadata sheet (§4.2)
- [ ] Implement PDF export: export the currently displayed dashboard to a PDF file; preserve charts, tables, metric help, and data quality notes; ensure readability and professional formatting (§4.2)
- [ ] Validate export privacy rules: no individual productivity data, no unnecessary personal data, no credentials or source code (§6)
- [ ] Add export tests: verify CSV structure, PDF rendering, and privacy rules

---

## Phase 3 — Integration

- [ ] Wire all connectors into the weekly-refresh runner: define execution order, dependency between steps, and partial-failure behavior
- [ ] Implement configuration UI or config file for administrators: source URLs, API credentials (via env/secrets), project/team mappings, Jira board IDs, transition names, debt field IDs, severity/size scales, debt prioritization matrix, labor rate, currency (§4.3, §9)
- [ ] Integrate debt prioritization into the refresh pipeline: run after connector + normalization steps complete for the period; apply the configured matrix; store priority ranks with evidence
- [ ] Implement access control: restrict dashboard to authorized roles (team members, product owner, champion, leadership); integrate with the selected SSO/auth system (§6, §9.10)
- [ ] Add operational logging: record refresh start/end, per-connector record counts, error types, and metric calculation period to a queryable log (§6)
- [ ] Validate end-to-end data flow with real (or realistic sanitized) data: Jira → normalization → metric layer → dashboard for the MVP team, one completed sprint
- [ ] Test graceful degradation paths: simulate missing Jira fields, unavailable coverage source, zero-denominator metrics, and partial connector failures; verify "unavailable" states are displayed correctly

---

## Phase 4 — Testing

### Unit Tests

- [ ] Write unit tests for **progress versus plan** calculation: valid inputs, zero denominator, missing commitment, scope changes, carryover
- [ ] Write unit tests for **team throughput** calculation: valid inputs, missing story points, incomplete issues
- [ ] Write unit tests for **size-adjusted cycle time** calculation: valid inputs, missing timestamps, missing story points, zero story points, negative elapsed time
- [ ] Write unit tests for **test line coverage** calculation: valid inputs, missing coverage source, coverage unavailable
- [ ] Write unit tests for **defect leakage** calculation: valid inputs, zero denominator, missing release linkage, duplicate defects
- [ ] Write unit tests for **debt prioritization matrix**: valid inputs, missing size, missing severity, invalid scale values, tie handling
- [ ] Write unit tests for each connector's field mapping and missing-data handling
- [ ] Write unit tests for the normalization layer: key mapping, duplicate handling, missing fields
- [ ] Write unit tests for the refresh-metadata tracking: timestamps, coverage %, unmatched records, connector failures

### Integration Tests

- [ ] Write integration tests for the full refresh pipeline using stubbed/mocked API responses: Jira → normalization → metric layer → storage
- [ ] Write integration tests for the dashboard views: verify correct data is displayed, missing-data states are shown, charts render correctly
- [ ] Write integration tests for CSV export: verify structure, content, and privacy rules
- [ ] Write integration tests for PDF export: verify rendering, content, and privacy rules

### Acceptance Tests

- [ ] Test acceptance criterion: "Only completed sprints are reported as completed outcomes, and the reporting period is visible" — verify in-progress sprint is excluded, reporting period is displayed
- [ ] Test acceptance criterion: "Team-level planned/completed work, throughput, and cycle-time trends remain separate; story points are never compared or rolled up across teams" — verify MVP team results are isolated (multi-team test deferred to post-MVP)
- [ ] Test acceptance criterion: "Progress-versus-plan uses the agreed sprint-start commitment and makes scope changes/carryover visible" — verify numerator/denominator, scope changes, and carryover are displayed
- [ ] Test acceptance criterion: "Cycle time includes only completed stories with valid dates and sizing and displays its configured definition" — verify missing-data exclusion and definition display
- [ ] Test acceptance criterion: "Line coverage is compared with the >90% target only when valid CI/test data is available; missing data is not shown as zero" — verify "Coverage unavailable" state
- [ ] Test acceptance criterion: "Defect leakage uses unique defects for the same release, displays numerator and denominator, compares with the <1% target, and shows N/A when the denominator is unavailable or zero" — verify deduplication, N/A state, and target comparison
- [ ] Test acceptance criterion: "Technical-debt candidates show size, impact/risk evidence, source links, and missing fields; priority ordering is transparent and subject to human review" — verify missing-field display and matrix transparency
- [ ] Test acceptance criterion: "CSV and PDF exports match the selected filters and preserve privacy and metric notes" — verify export content and privacy rules
- [ ] Test acceptance criterion: "Refresh timestamp, coverage, missing mappings, and source failures are visible" — verify data quality panel
- [ ] Test acceptance criterion: "No individual productivity ranking or unsupported causal claim is presented" — verify privacy rules and metric caveats

### Additional Tests

- [ ] Test privacy rules: verify no individual productivity data appears in dashboard output or exports (§6)
- [ ] Test idempotency: run the refresh pipeline twice on the same date; assert stored results are identical and no duplicates are created
- [ ] Test partial-failure visibility: simulate a connector failure mid-run; assert prior valid results are intact and the failure is surfaced in the data quality panel
- [ ] Test configuration validation: invalid Jira board ID, missing required fields, malformed URLs, invalid severity/size scales
- [ ] Test access control: unauthorized user cannot access dashboard, authorized user can access dashboard, role-based access works correctly

---

## Phase 5 — Documentation

- [ ] Write user-facing metric definitions: formulas, units, source data, comparison limits, and missing-data behavior for every metric — suitable for the in-dashboard metric-help panel (§4.1)
- [ ] Write administrator setup guide: environment variables, secret management, source configuration, Jira board/field IDs, transition names, debt field IDs, severity/size scales, debt prioritization matrix, first-run refresh, and weekly-refresh scheduling
- [ ] Write a data dictionary: all storage schema tables and fields, with source, transform logic, and privacy classification
- [ ] Write the open-decisions register: document the 11 open decisions from §9 with status, resolution date, and owner
- [ ] Write a known-limitations and assumptions page for dashboard readers: what the dashboard does not assert, what is self-reported, what baselines are based on, and what data sources are unavailable
- [ ] Add inline docstrings to all public functions in the metric layer and connectors
- [ ] Write a troubleshooting guide: common errors, missing-data scenarios, connector failures, and how to interpret data quality warnings

---

## Post-MVP Backlog

These items are out of scope for the MVP but should be planned for the next release.

### Second Team and Multi-Sprint Trends

- [ ] Add second team to configuration: confirm Jira board ID, sprint calendar, and team-to-board mapping
- [ ] Extend storage schema: support multiple teams and historical sprint data
- [ ] Extend connectors: fetch historical sprint data for both teams (confirm data availability first)
- [ ] Implement multi-sprint trend charts: planned vs completed, throughput, cycle time, coverage, defect leakage over time for each team separately
- [ ] Add sprint/date range filter: allow selection of one or more completed sprints per team
- [ ] Update CSV/PDF export: include multi-sprint trend data

### Project-Level Aggregation

- [ ] Implement project-level roll-up: aggregate only mathematically meaningful metrics (defect counts, coverage if comparable); exclude story-point comparisons across teams
- [ ] Add project-level view: show aggregated quality trends and project-wide debt candidates
- [ ] Add visible legend: story points are relative and not comparable across teams (§4.1, §4.3)

### CI/Test and Defect Integration

- [ ] Identify CI/test source: confirm system, API, fields, and access (§9.7)
- [ ] Implement CI/test connector: fetch line coverage results by project/release or sprint
- [ ] Identify defect/release source: confirm system, fields, and access (§9.8)
- [ ] Implement defect connector: fetch unique pre-production and production defects linked to releases; handle deduplication and release linkage

### Automated Weekly Refresh

- [ ] Add scheduled execution (cron / cloud scheduler) with alerting on failure (§4.2, §9.11)
- [ ] Add refresh-failure notification to the operational owner (§9.11)
- [ ] Implement refresh-failure recovery: retry logic, partial-refresh rollback, and manual re-run support

### Additional Features

- [ ] Add drill-down views: click on a metric to see issue-level evidence without individual productivity measures (§4.1)
- [ ] Add historical baseline comparison: compare post-change metrics against a pre-change baseline using identical definitions (requires validated historical data)
- [ ] Add interactive filters: team, sprint, date range, issue type, status
- [ ] Add user preferences: save filter selections, chart types, and export formats

---

## Open Decisions (from spec §9)

Track these during Phase 2 — each blocks or constrains at least one task above.

| # | Decision | Blocks | Status |
|---|---|---|---|
| OD-1 | Confirm Jira project key, board IDs, team-to-project mappings, sprint calendars, and whether teams share sprint boundaries | Phase 2a (Jira connector), Phase 2d (metrics) | Open |
| OD-2 | Confirm source schemas, field IDs, API/export access, and credential configuration for Jira, Confluence, GitHub, and spreadsheets | Phase 2a (all connectors) | Open |
| OD-3 | Confirm Jira fields/labels that identify technical-debt issues and define the meaning and scale of estimated size and impact/risk severity | Phase 2a (debt fetcher), Phase 2d (debt prioritization) | Open |
| OD-4 | Agree the transparent debt-prioritization matrix, including tie handling and the evidence needed to display a candidate | Phase 2d (debt prioritization) | Open |
| OD-5 | Confirm whether sprint-start commitments are available historically and how additions, removals, and carryover are represented | Phase 2a (Jira connector), Phase 2d (progress vs plan) | Open |
| OD-6 | Confirm cycle-time start/end events, timezone, and displayed unit | Phase 2a (transition parser), Phase 2d (cycle time) | Open |
| OD-7 | Identify the future CI/test source for line coverage and define its aggregation period and threshold handling | Post-MVP (CI/test connector) | Open |
| OD-8 | Identify the defect/release source and confirm release linkage, deduplication, and how defects crossing reporting periods are assigned | Phase 2a (defect fetcher), Phase 2d (defect leakage) | Open |
| OD-9 | Confirm whether actual effort hours are required; story points alone are relative estimates and cannot report hours spent | Phase 2d (metrics) | Open |
| OD-10 | Confirm hosting, UI framework, storage, SSO/access roles, data retention, and export-generation approach | Phase 0 (tech selection), Phase 3 (access control) | Open |
| OD-11 | Define refresh-failure ownership, notifications, and operational expectations | Post-MVP (automated refresh) | Open |
