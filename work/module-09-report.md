# Module 09 Completion Report

## Tracked Files
.vscode/settings.json
PROJECT_IDEAS.md
TODO.md
backlog.md
project_spec.md
work/csv_to_json.py
work/module-08-report.md
work/status-report-template.md
work/weekly_status_automation/weekly_status_report.py

## Backlog Commit History
3e99ddb Added the 'decisions made' section
f90452c baseline backlog.md

## backlog.md Contents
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
