# AI Adoption Value Dashboard

## Overview

The AI Adoption Value Dashboard (`ai_adoption_value_dashboard.py`) generates comprehensive reports on AI adoption value articulation, implementing Phase 2 of the project specification. It calculates ROI, tracks AI costs, measures productivity improvements, and assesses AI maturity levels.

## Features

- **ROI Calculation**: Computes return on investment from AI adoption
- **Cost Tracking**: Monitors token costs and license fees
- **Value Measurement**: Tracks gross labor value and net value
- **Baseline Comparisons**: Compares current metrics against pre-adoption baseline
- **Quality Metrics**: Monitors rework rates and quality improvements
- **Maturity Assessment**: System-calculated AI maturity levels (0-4)
- **Multiple Output Formats**: Text, JSON, summary, and portfolio views
- **Mock Data**: Built-in demonstration data for Warriors and Phoenix projects

## Usage

### Basic Usage

```bash
# Generate text report for Warriors project
python tools/ai_adoption_value_dashboard.py --project Warriors

# Generate JSON report for Phoenix project
python tools/ai_adoption_value_dashboard.py --project Phoenix --format json

# Generate executive summary
python tools/ai_adoption_value_dashboard.py --project Warriors --format summary

# Generate portfolio overview
python tools/ai_adoption_value_dashboard.py --portfolio
```

### Command-Line Arguments

- `--project PROJECT`: Project name to report on (e.g., Warriors, Phoenix)
- `--format {text,json,summary,portfolio}`: Output format (default: text)
- `--portfolio`: Generate portfolio-level report for all projects
- `--data-file DATA_FILE`: Path to JSON data file (optional, uses mock data if not provided)
- `--output OUTPUT`: Output file path (optional, prints to stdout if not provided)

### Output Formats

1. **text** (default): Full detailed dashboard with all metrics, visual indicators, and comprehensive notes
2. **json**: Machine-readable JSON format for integration with other tools
3. **summary**: Executive summary with key metrics only (ROI, net value, maturity)
4. **portfolio**: Portfolio-level overview of all projects with aggregated totals

## AI Maturity Levels

The system automatically calculates AI maturity based on evidence (§4.3 of spec):

- **Level 0**: No evidenced adoption
- **Level 1**: Ad hoc use (unstructured, no baseline)
- **Level 2**: Planned and measured (systematic with baseline)
- **Level 3**: Human-in-the-loop scale (>50% artifacts AI-assisted)
- **Level 4**: End-to-end workflow (requirements through deployment)

Maturity levels are system-calculated and cannot be manually overridden.

## Key Metrics

### Financial Metrics
- **ROI**: (Gross Labor Value - Direct AI Cost) / Direct AI Cost × 100%
- **Gross Labor Value**: Approved AI Hours × Loaded Labor Rate
- **Direct AI Cost**: Token Cost + License Fees
- **Net Value**: Gross Labor Value - Direct AI Cost

### Productivity Metrics
- **Throughput Change**: % change vs pre-adoption baseline
- **Cycle Time Change**: % change vs pre-adoption baseline
- **Rework Rate**: % of work requiring rework

### Quality Metrics
- **Test Coverage**: % of code covered by tests
- **Defect Leakage**: % of defects found in production

## Data File Format

To use real data instead of mock data, provide a JSON file with this structure:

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

### Optional Fields

All other fields are optional. Missing data will be shown as "N/A" in reports.

### Calculated Fields

The tool automatically calculates derived values if base values are provided:

- **gross_labor_value**: Calculated as `approved_ai_hours_saved × loaded_labor_rate` if not provided
- **direct_ai_cost**: Calculated as `token_cost + license_cost` if not provided
- **net_value**: Calculated as `gross_labor_value - direct_ai_cost` if not provided
- **roi_percentage**: Calculated as `(gross_labor_value - direct_ai_cost) / direct_ai_cost × 100%` if not provided

You can provide these calculated fields directly in the JSON, or let the tool calculate them from the base values.

## Mock Data

The tool includes mock data for two projects:

### Warriors Project
- Period: Nov 1 - Dec 31, 2026
- ROI: 1630.8%
- Net Value: $53,000
- Maturity: Level 2 (Planned and measured)
- Throughput improvement: 33.3%

### Phoenix Project
- Period: Nov 1 - Dec 31, 2026
- ROI: 1494.0%
- Net Value: $44,520
- Maturity: Level 3 (Human-in-the-loop scale)
- Throughput improvement: 25.7%

## Examples

### Example 1: Generate Text Report

```bash
python tools/ai_adoption_value_dashboard.py --project Warriors --format text
```

Output includes:
- Project overview with period and currency
- Financial metrics (ROI, costs, value)
- Productivity metrics (throughput, cycle time)
- Quality metrics (coverage, defect leakage)
- AI maturity assessment
- Comprehensive notes about metric interpretation

### Example 2: Save JSON Report to File

```bash
python tools/ai_adoption_value_dashboard.py --project Phoenix --format json --output phoenix_report.json
```

### Example 3: Generate Portfolio Overview

```bash
python tools/ai_adoption_value_dashboard.py --portfolio
```

Output includes:
- Summary for each project
- Portfolio totals (net value, AI cost, ROI)
- Note about story point non-aggregation

### Example 4: Use Custom Data File

```bash
python tools/ai_adoption_value_dashboard.py --project MyProject --data-file my_ai_data.json
```

## Important Notes

1. **Story Points**: Story points are relative estimates within teams and are never aggregated or compared across teams
2. **ROI Interpretation**: Gross labor value is self-reported and does not establish causality
3. **N/A Handling**: Missing data is shown as "N/A", never as zero
4. **Maturity Levels**: System-calculated based on evidence, cannot be manually set
5. **Baseline Comparisons**: Require pre-adoption baseline data to be meaningful

## Integration with Phase 1

This tool implements Phase 2 (AI Adoption Value Articulation) and builds on Phase 1 (Project Reporting Foundation). Use `project_report.py` for sprint-based project reporting and this tool for AI-specific value metrics.

## Related Files

- `project_report.py`: Phase 1 project reporting tool
- `sample_sprint_data.json`: Example data structure for project reports
- `project_spec.md`: Complete specification (§4.5 for AI metrics, §4.3 for maturity levels)
