# Project Report Tool Instructions

## When to Use

- Use `tools/project_report.py` when asked to generate a project progress report for a completed sprint.
- Use for Phase 1 project reporting: progress vs plan, throughput, cycle time, test coverage, defect leakage, and technical debt.
- Do not use for AI adoption value metrics (ROI, AI costs, maturity levels) — use `tools/ai_adoption_value_dashboard.py` instead.
- Confirm the sprint number before running; the script requires a positive integer sprint identifier.

## How to Invoke

Invoke from the project root with:
```bash
python tools/project_report.py --sprint <sprint_number> [options]
```

### Required Arguments

- `--sprint <number>`: Sprint number to report on (must be a positive integer)

### Optional Arguments

- `--format {text,json}`: Output format (default: text)
  - `text`: Human-readable formatted report with visual indicators
  - `json`: Machine-readable JSON format for integration
- `--data-file <path>`: Path to JSON data file (uses mock data if not provided)
- `--output <path>`: Output file path (prints to stdout if not provided)

## Input Validation

- Sprint number must be a positive integer (1, 2, 3, ...)
- If using mock data, only sprints 1 and 2 are available
- If using a custom data file, the file must exist and contain valid JSON
- The data file must have a `sprints` array with objects matching the expected structure

## Output Interpretation

The tool reports these Phase 1 metrics (§4.4 of project_spec.md):

### Progress vs Plan
- **Committed Points**: Story points committed at sprint start
- **Completed Points**: Story points actually completed
- **Progress %**: (Completed / Committed) × 100%
- **Scope Changes**: Added and removed points during sprint
- **Carryover**: Points carried over from previous sprint

### Quality Metrics
- **Line Coverage**: % of code covered by tests (target: >90%)
  - ✓ if ≥90%, ✗ if <90%, N/A if missing
- **Defect Leakage**: (Production Defects / Total Defects) × 100% (target: <1%)
  - ✓ if <1%, ✗ if ≥1%, N/A if denominator is zero or data missing
  - Never treat missing data as zero

### Technical Debt
- **Debt Items Identified**: New technical debt items found
- **Debt Items Resolved**: Technical debt items fixed
- **Net Change**: Resolved - Identified (positive means debt reduced)

### Cycle Time
- **Average Cycle Time**: Days from start to completion for completed stories

## Presentation Guidelines

- Present the report output as-is; do not reformat or summarize unless explicitly asked
- For text format, preserve the visual indicators (✓/✗/⚠) and formatting
- For JSON format, the output is suitable for programmatic consumption
- Identify the sprint number, team name, and date range in your response
- Highlight any metrics that don't meet targets (coverage <90%, defect leakage ≥1%)
- If scope changes are significant, mention them as context for progress percentage

## Mock Data

The tool includes demonstration data for two sprints:

- **Sprint 1** (Warriors, Nov 16-30, 2026): 87.5% progress, coverage below target, 0% defect leakage
- **Sprint 2** (Warriors, Dec 1-15, 2026): 91.4% progress, coverage meets target, 16.7% defect leakage (high)

When using mock data, inform the user that only sprints 1 and 2 are available.

## Custom Data Files

To use real sprint data, the user must provide a JSON file with this structure:

```json
{
  "sprints": [
    {
      "sprint_number": 1,
      "sprint_start": "2026-11-16",
      "sprint_end": "2026-11-30",
      "team_name": "Warriors",
      "committed_points": 32,
      "completed_points": 28,
      "added_points": 5,
      "removed_points": 2,
      "carryover_points": 4,
      "line_coverage": 87.5,
      "production_defects": 0,
      "total_defects": 8,
      "debt_items_identified": 3,
      "debt_items_resolved": 1,
      "avg_cycle_time_days": 3.2
    }
  ]
}
```

All fields except `sprint_number`, `sprint_start`, `sprint_end`, and `team_name` are optional.

## Error Handling

- If the sprint is not found, report the error and suggest checking the sprint number or data file
- If using mock data and sprint >2 is requested, inform the user only sprints 1-2 are available
- If the data file cannot be read or parsed, report the error with the file path
- Do not invent or estimate sprint data; only use data from the tool or data file

## Integration with Other Tools

- This tool implements **Phase 1** (Project Reporting Foundation)
- For **Phase 2** (AI Adoption Value Articulation), use `tools/ai_adoption_value_dashboard.py`
- Both tools can be used together for comprehensive project and AI value reporting
- Story points are team-specific and should never be aggregated across teams

## Example Usage

**User request**: "Generate a report for sprint 1"

**Your response**:
```bash
python tools/project_report.py --sprint 1
```

Then present the output, highlighting:
- Progress percentage (87.5%)
- Coverage status (below 90% target)
- Defect leakage status (meets <1% target)
- Technical debt net change

**User request**: "Show me sprint 2 in JSON format"

**Your response**:
```bash
python tools/project_report.py --sprint 2 --format json
```

Then present the JSON output as-is.

## Important Notes

- Story points are relative estimates within a team; never compare or aggregate across teams
- Missing data is shown as "N/A", never as zero
- Defect leakage is N/A if total defects is zero (cannot divide by zero)
- The tool uses the workspace Python environment (.venv/bin/python if available)
- See `tools/README_project_report.md` for detailed documentation
- See `project_spec.md` §4.4 for metric definitions and targets
