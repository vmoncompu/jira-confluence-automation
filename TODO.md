# TODO
# Project Tasks

## Phase 1: Setup
– [x] Create project repository
– [x] Configure .gitignore
– [x] Set up development environment

## Phase 2: Implementation
– [x] Create data fetching module
– [x] Build report template
– [x] Add formatting logic

## Progress Notes
_AI updates this section as work progresses_
- Phase 1 complete: configured VS Code to use the existing Python 3.14 virtual environment; project scripts use the standard library.
- Phase 2 complete: `work/weekly_status_automation/weekly_status_report.py` implements all three items — `AtlassianApi` + `get_all_sprints`/`get_sprint_issues` for data fetching, `build_report()` for the report template, and `markdown_to_storage()` for Confluence Storage Format conversion. All 7 unit tests pass.