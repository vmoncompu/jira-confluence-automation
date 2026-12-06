# AI Adoption Value Dashboard Instructions

## When to Use

- Use `tools/ai_adoption_value_dashboard.py` when asked to generate AI adoption value metrics, ROI analysis, or AI maturity assessment.
- Use for Phase 2 reporting: ROI, AI costs (token + license), gross labor value, net value, baseline comparisons, and AI maturity levels.
- Do not use for general sprint progress reporting (progress vs plan, basic quality metrics) — use `tools/project_report.py` instead.
- Confirm the project name before running; the script requires a project identifier or `--portfolio` flag.

## How to Invoke

Invoke from the project root with:
```bash
python tools/ai_adoption_value_dashboard.py --project <project_name> [options]
```

Or for portfolio view:
```bash
python tools/ai_adoption_value_dashboard.py --portfolio [options]
```

### Required Arguments

Either one of:
- `--project <name>`: Project name to report on (e.g., Warriors, Phoenix)
- `--portfolio`: Generate portfolio-level report for all projects

### Optional Arguments

- `--format {text,json,summary,portfolio}`: Output format (default: text)
  - `text`: Full detailed dashboard with all metrics, visual indicators, and comprehensive notes
  - `json`: Machine-readable JSON format for integration with other tools
  - `summary`: Executive summary with key metrics only (ROI, net value, maturity)
  - `portfolio`: Portfolio-level overview of all projects with aggregated totals
- `--data-file <path>`: Path to JSON data file (uses mock data if not provided)
- `--output <path>`: Output file path (prints to stdout if not provided)

## Input Validation

- Project name is case-sensitive when using mock data (Warriors, Phoenix)
- If using mock data, only Warriors and Phoenix projects are available
- If using a custom data file, the file must exist and contain valid JSON
- The data file must have a `projects` array with objects matching the expected structure
- Portfolio mode requires either a data file or uses all available mock projects

## Output Interpretation

The tool reports these Phase 2 metrics (§4.5, §4.6, §4.7 of project_spec.md):

### Financial Metrics (§4.5)
- **ROI**: (Gross Labor Value - Direct AI Cost) / Direct AI Cost × 100%
  - N/A if direct AI cost is zero or missing
  - Self-reported, does not establish causality
- **Gross Labor Value**: Approved AI Hours × Loaded Labor Rate
- **Direct AI Cost**: Token Cost + License Cost
- **Net Value**: Gross Labor Value - Direct AI Cost

### Productivity Metrics (§4.7 - Baseline Comparison)
- **Throughput Change**: % change vs pre-adoption baseline
  - Positive means improvement
- **Cycle Time Change**: % change vs pre-adoption baseline
  - Negative means improvement (faster)
- Requires baseline data to be meaningful

### Quality Metrics (§4.6)
- **Rework Rate**: % of stories requiring rework
- **Test Coverage**: % of code covered by tests
- **Change Failure Rate**: % of changes causing production issues

### AI Maturity Assessment (§4.3)
- **Level 0**: No evidenced adoption
- **Level 1**: Ad hoc use (unstructured, no baseline)
- **Level 2**: Planned and measured (systematic with baseline)
- **Level 3**: Human-in-the-loop scale (>50% artifacts AI-assisted)
- **Level 4**: End-to-end workflow (requirements through deployment)
- System-calculated based on evidence; managers cannot override

## Presentation Guidelines

- Present the report output as-is; do not reformat or summarize unless explicitly asked
- For text format, preserve the visual indicators (✓/✗/⚠) and formatting
- For JSON format, the output is suitable for programmatic consumption
- For summary format, focus on the three key metrics: ROI, net value, and maturity level
- For portfolio format, present aggregated totals and per-project summaries
- Identify the project name, reporting period, and currency in your response
- Highlight exceptional ROI (>1000%) or maturity achievements (Level 3+)
- Note that gross labor value is self-reported and does not establish causality
- Emphasize that story points are never aggregated across projects

## Mock Data

The tool includes demonstration data for two projects:

- **Warriors** (Nov 1 - Dec 31, 2026): 
  - ROI: 1630.8%
  - Net Value: $53,000
  - Maturity: Level 2 (Planned and measured)
  - Throughput improvement: 33.3%
  
- **Phoenix** (Nov 1 - Dec 31, 2026):
  - ROI: 1494.0%
  - Net Value: $44,520
  - Maturity: Level 3 (Human-in-the-loop scale)
  - Throughput improvement: 25.7%

When using mock data, inform the user that only Warriors and Phoenix projects are available.

## Custom Data Files

To use real project data, the user must provide a JSON file with this structure:

```json
{
  "projects": [
    {
      "project_name": "Warriors",
      "reporting_period_start": "2026-11-01",
      "reporting_period_end": "2026-12-31",
      "approved_ai_hours_saved": 450.0,
      "loaded_labor_rate": 125.0,
      "token_cost": 1250.0,
      "license_cost": 2000.0,
      "currency": "USD",
      "baseline_throughput": 30.0,
      "baseline_cycle_time": 3.0,
      "throughput_change_percentage": 33.3,
      "cycle_time_change_percentage": -33.3,
      "rework_rate_percentage": 8.5,
      "test_coverage_percentage": 92.0,
      "change_failure_rate_percentage": 0.5,
      "maturity_level": 2,
      "maturity_level_name": "Planned and measured",
      "maturity_evidence": "Systematic AI use with baseline and measurements"
    }
  ]
}
```

### Required Fields

Only three fields are required:
- `project_name`: Name of the project
- `reporting_period_start`: Start date (YYYY-MM-DD format)
- `reporting_period_end`: End date (YYYY-MM-DD format)

### Calculated Fields

The tool automatically calculates derived values from base inputs:
- `gross_labor_value` = `approved_ai_hours_saved` × `loaded_labor_rate`
- `direct_ai_cost` = `token_cost` + `license_cost`
- `net_value` = `gross_labor_value` - `direct_ai_cost`
- `roi_percentage` = (`gross_labor_value` - `direct_ai_cost`) / `direct_ai_cost` × 100%

You can provide these calculated fields directly, or let the tool calculate them.

## Error Handling

- If the project is not found, report the error and suggest checking the project name or data file
- If using mock data and an unknown project is requested, inform the user only Warriors and Phoenix are available
- If the data file cannot be read or parsed, report the error with the file path
- If required arguments are missing, show the help message
- Do not invent or estimate project data; only use data from the tool or data file

## Integration with Other Tools

- This tool implements **Phase 2** (AI Adoption Value Articulation)
- For **Phase 1** (Project Reporting Foundation), use `tools/project_report.py`
- Both tools can be used together for comprehensive project and AI value reporting
- Story points are team-specific and should never be aggregated across teams or projects
- Portfolio ROI aggregates net value and direct AI cost, but not story points

## Example Usage

**User request**: "Show me the AI adoption value dashboard for Warriors"

**Your response**:
```bash
python tools/ai_adoption_value_dashboard.py --project Warriors
```

Then present the output, highlighting:
- ROI percentage (1630.8%)
- Net value ($53,000)
- AI maturity level (Level 2 - Planned and measured)
- Productivity improvements (33.3% throughput, -33.3% cycle time)

**User request**: "Generate an executive summary for Phoenix in JSON format"

**Your response**:
```bash
python tools/ai_adoption_value_dashboard.py --project Phoenix --format summary
```

Then present the summary output focusing on key metrics.

**User request**: "Show me a portfolio overview of all AI projects"

**Your response**:
```bash
python tools/ai_adoption_value_dashboard.py --portfolio
```

Then present the portfolio report with:
- Per-project summaries
- Portfolio totals (net value, AI cost, ROI)
- Note about story point non-aggregation

## Important Notes

- **ROI Interpretation**: Gross labor value is self-reported and does not establish causality between AI use and productivity gains
- **Story Points**: Story points are relative estimates within teams; never aggregate or compare across teams/projects
- **N/A Handling**: Missing data is shown as "N/A", never as zero
- **Maturity Levels**: System-calculated based on evidence; managers cannot manually override
- **Baseline Comparisons**: Require pre-adoption baseline data to be meaningful
- **Currency**: Default is USD; specify currency in data file if different
- **Calculated Fields**: The tool auto-calculates ROI, net value, etc. from base inputs if not provided
- The tool uses the workspace Python environment (.venv/bin/python if available)
- See `tools/README_ai_adoption_value_dashboard.md` for detailed documentation
- See `project_spec.md` §4.3 (maturity), §4.5 (AI metrics), §4.6 (quality), §4.7 (baseline) for metric definitions

## Output Format Details

### Text Format
- Full detailed report with all sections
- Visual indicators: ✓ (good), ✗ (needs attention), ⚠ (warning)
- Comprehensive notes about metric interpretation
- Best for human review and presentation

### JSON Format
- Machine-readable structured data
- All metrics as key-value pairs
- Suitable for integration with other tools
- Best for programmatic consumption

### Summary Format
- Executive summary with key metrics only
- ROI, net value, and maturity level
- Delivery changes and quality highlights
- Best for quick status updates

### Portfolio Format
- Multi-project overview
- Per-project summaries with key metrics
- Aggregated portfolio totals
- Note about story point non-aggregation
- Best for leadership reporting across projects
