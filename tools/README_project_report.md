# Project Report Tool

Generate project progress reports for completed sprints based on the Project Reporting and AI Adoption Value Dashboard specification.

## Usage

```bash
python tools/project_report.py --sprint <sprint_number> [options]
```

## Options

- `--sprint SPRINT` (required): Sprint number to report on
- `--format {text,json}`: Output format (default: text)
- `--data-file DATA_FILE`: Path to JSON data file (optional, uses mock data if not provided)
- `--output OUTPUT`: Output file path (optional, prints to stdout if not provided)

## Examples

### Basic usage with mock data
```bash
python tools/project_report.py --sprint 1
```

### Generate JSON output
```bash
python tools/project_report.py --sprint 2 --format json
```

### Use custom data file
```bash
python tools/project_report.py --sprint 3 --data-file tools/sample_sprint_data.json
```

### Save report to file
```bash
python tools/project_report.py --sprint 1 --output sprint1_report.txt
```

## Mock Data

The tool includes mock data for sprints 1 and 2 for demonstration purposes:

- **Sprint 1**: Warriors team, Nov 16-30, 2026
  - 28/32 story points completed (87.5%)
  - 87.5% line coverage (below 90% target)
  - 0% defect leakage (meets <1% target)
  
- **Sprint 2**: Warriors team, Dec 1-15, 2026
  - 32/35 story points completed (91.4%)
  - 91.2% line coverage (meets 90% target)
  - 16.7% defect leakage (above 1% target)

## Data File Format

To use your own sprint data, create a JSON file with this structure:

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

See `tools/sample_sprint_data.json` for a complete example.

## Metrics Reported

### Delivery Metrics
- **Progress vs Plan**: Completed vs committed story points
- **Scope Changes**: Points added, removed, and carried over
- **Cycle Time**: Average days from start to completion

### Quality Metrics
- **Test Coverage**: Line coverage percentage (target: >90%)
- **Defect Leakage**: Production defects / total defects (target: <1%)

### Technical Debt
- **Identified**: New debt items found
- **Resolved**: Debt items addressed

## Notes

- Story points are relative estimates within a team and should not be compared across teams
- N/A indicates data is unavailable for the metric
- Defect leakage = production defects / total defects for the same release
- All metrics align with the Phase 1 requirements in `project_spec.md`

## Related Files

- `project_spec.md`: Full specification for the dashboard
- `tools/sample_sprint_data.json`: Example data file
