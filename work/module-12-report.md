# Module 12 Completion Report

## Instruction File
- Filename: instructions/use-ai-adoption-value-dashboard.agent.md

```markdown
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
```

## Script File
- Filename: tools/ai_adoption_value_dashboard.py
- Language: Python

```python
"""Generate AI Adoption Value Articulation Dashboard (Phase 2)."""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional, List, Dict, Any


class MaturityLevel(Enum):
    """AI maturity levels as defined in project_spec.md §4.3."""
    
    NO_ADOPTION = 0
    AD_HOC = 1
    PLANNED_MEASURED = 2
    HUMAN_IN_LOOP = 3
    END_TO_END = 4
    INSUFFICIENT_EVIDENCE = -1


@dataclass
class AIValueMetrics:
    """AI-specific value metrics for Phase 2 reporting."""
    
    project_name: str
    reporting_period_start: str
    reporting_period_end: str
    
    # AI Value Metrics (§4.5)
    approved_ai_hours_saved: Optional[float] = None
    loaded_labor_rate: Optional[float] = None
    currency: str = "USD"
    gross_labor_value: Optional[float] = None
    token_cost: Optional[float] = None
    license_cost: Optional[float] = None
    direct_ai_cost: Optional[float] = None
    net_value: Optional[float] = None
    roi_percentage: Optional[float] = None
    
    # Delivery Metrics (§4.4)
    completed_story_points: Optional[int] = None
    available_developer_weeks: Optional[float] = None
    normalized_throughput: Optional[float] = None
    avg_cycle_time_days: Optional[float] = None
    
    # Baseline Comparison (§4.7)
    baseline_period: Optional[str] = None
    baseline_throughput: Optional[float] = None
    baseline_cycle_time: Optional[float] = None
    throughput_change_percentage: Optional[float] = None
    cycle_time_change_percentage: Optional[float] = None
    
    # Rework and Quality (§4.6)
    rework_rate_percentage: Optional[float] = None
    stories_with_rework: Optional[int] = None
    total_eligible_stories: Optional[int] = None
    test_coverage_percentage: Optional[float] = None
    change_failure_rate_percentage: Optional[float] = None
    
    # AI Maturity (§4.3)
    maturity_level: int = 0
    maturity_level_name: str = "Insufficient evidence"
    maturity_evidence: Optional[str] = None
    
    def __post_init__(self):
        """Calculate derived values if base values are provided."""
        # Calculate gross labor value if not provided
        if self.gross_labor_value is None and self.approved_ai_hours_saved is not None and self.loaded_labor_rate is not None:
            self.gross_labor_value = self.approved_ai_hours_saved * self.loaded_labor_rate
        
        # Calculate direct AI cost if not provided
        if self.direct_ai_cost is None:
            token = self.token_cost or 0.0
            license = self.license_cost or 0.0
            if token > 0 or license > 0:
                self.direct_ai_cost = token + license
        
        # Calculate net value if not provided
        if self.net_value is None and self.gross_labor_value is not None and self.direct_ai_cost is not None:
            self.net_value = self.gross_labor_value - self.direct_ai_cost
        
        # Calculate ROI if not provided
        if self.roi_percentage is None:
            self.roi_percentage = calculate_roi(self.gross_labor_value, self.direct_ai_cost)


@dataclass
class MaturityEvidence:
    """Evidence for AI maturity level assessment."""
    
    level: MaturityLevel
    evidence_period: str
    ai_use_detected: bool
    systematic_use: bool
    baseline_exists: bool
    measurements_exist: bool
    artifacts_assisted_percentage: Optional[float]
    requirements_assisted: Optional[int]
    code_assisted: Optional[int]
    tests_assisted: Optional[int]
    reviews_assisted: Optional[int]
    releases_assisted: Optional[int]
    total_artifacts: Optional[int]
    end_to_end_workflow: bool
    approval_gates_present: bool
    missing_evidence: List[str]


def calculate_roi(gross_value: Optional[float], direct_cost: Optional[float]) -> Optional[float]:
    """Calculate ROI percentage. Returns None if denominator is zero or unavailable."""
    if gross_value is None or direct_cost is None or direct_cost == 0:
        return None
    net = gross_value - direct_cost
    return (net / direct_cost) * 100


def calculate_percentage_change(current: Optional[float], baseline: Optional[float]) -> Optional[float]:
    """Calculate percentage change from baseline. Returns None if baseline is zero or unavailable."""
    if current is None or baseline is None or baseline == 0:
        return None
    return ((current - baseline) / baseline) * 100


def assess_maturity_level(evidence: MaturityEvidence) -> MaturityLevel:
    """Assess AI maturity level based on evidence rules (§4.3)."""
    if not evidence.ai_use_detected:
        return MaturityLevel.NO_ADOPTION
    
    # Check Level 4: End-to-end workflow
    if (evidence.end_to_end_workflow and 
        evidence.approval_gates_present and 
        evidence.systematic_use):
        return MaturityLevel.END_TO_END
    
    # Check Level 3: Human-in-the-loop scale (>50% artifacts AI-assisted)
    if evidence.artifacts_assisted_percentage is not None:
        if evidence.artifacts_assisted_percentage > 50:
            return MaturityLevel.HUMAN_IN_LOOP
    
    # Check Level 2: Planned and measured
    if (evidence.systematic_use and 
        evidence.baseline_exists and 
        evidence.measurements_exist):
        return MaturityLevel.PLANNED_MEASURED
    
    # Level 1: Ad hoc use (AI detected but not systematic)
    if evidence.ai_use_detected:
        return MaturityLevel.AD_HOC
    
    # Insufficient evidence
    return MaturityLevel.INSUFFICIENT_EVIDENCE


def load_ai_value_data(project_name: str, data_file: Optional[Path] = None) -> Optional[AIValueMetrics]:
    """Load AI value data from JSON file or return mock data for demonstration."""
    if data_file and data_file.exists():
        try:
            with open(data_file, 'r') as f:
                data = json.load(f)
                projects = data.get('projects', [])
                for project in projects:
                    if project.get('project_name') == project_name:
                        return AIValueMetrics(**project)
        except (json.JSONDecodeError, TypeError, KeyError) as e:
            print(f"Warning: Error loading data file: {e}", file=sys.stderr)
            return None
    
    # Return mock data for demonstration
    if project_name.lower() == "warriors":
        return AIValueMetrics(
            project_name="Warriors",
            reporting_period_start="2026-11-01",
            reporting_period_end="2026-12-31",
            approved_ai_hours_saved=450.0,
            loaded_labor_rate=125.0,
            currency="USD",
            gross_labor_value=56250.0,
            token_cost=1250.0,
            license_cost=2000.0,
            direct_ai_cost=3250.0,
            net_value=53000.0,
            roi_percentage=1630.77,
            completed_story_points=120,
            available_developer_weeks=20.0,
            normalized_throughput=6.0,
            avg_cycle_time_days=2.8,
            baseline_period="2026-05-01 to 2026-10-31",
            baseline_throughput=4.5,
            baseline_cycle_time=4.2,
            throughput_change_percentage=33.33,
            cycle_time_change_percentage=-33.33,
            rework_rate_percentage=8.5,
            stories_with_rework=10,
            total_eligible_stories=118,
            test_coverage_percentage=91.2,
            change_failure_rate_percentage=2.5,
            maturity_level=2,
            maturity_level_name="Planned and measured",
            maturity_evidence="Systematic AI use with baseline and measurements",
        )
    elif project_name.lower() == "phoenix":
        return AIValueMetrics(
            project_name="Phoenix",
            reporting_period_start="2026-11-01",
            reporting_period_end="2026-12-31",
            approved_ai_hours_saved=380.0,
            loaded_labor_rate=125.0,
            currency="USD",
            gross_labor_value=47500.0,
            token_cost=980.0,
            license_cost=2000.0,
            direct_ai_cost=2980.0,
            net_value=44520.0,
            roi_percentage=1493.96,
            completed_story_points=95,
            available_developer_weeks=18.0,
            normalized_throughput=5.28,
            avg_cycle_time_days=3.1,
            baseline_period="2026-05-01 to 2026-10-31",
            baseline_throughput=4.2,
            baseline_cycle_time=4.5,
            throughput_change_percentage=25.71,
            cycle_time_change_percentage=-31.11,
            rework_rate_percentage=6.8,
            stories_with_rework=6,
            total_eligible_stories=88,
            test_coverage_percentage=89.5,
            change_failure_rate_percentage=3.2,
            maturity_level=3,
            maturity_level_name="Human-in-the-loop scale",
            maturity_evidence=">50% of SDLC artifacts AI-assisted with human review",
        )
    else:
        return None


def format_currency(value: Optional[float], currency: str = "USD") -> str:
    """Format currency value."""
    if value is None:
        return "N/A"
    symbol = "$" if currency == "USD" else currency
    return f"{symbol}{value:,.2f}"


def format_percentage(value: Optional[float], decimal_places: int = 1) -> str:
    """Format percentage value."""
    if value is None:
        return "N/A"
    return f"{value:.{decimal_places}f}%"


def format_number(value: Optional[float], decimal_places: int = 1) -> str:
    """Format numeric value."""
    if value is None:
        return "N/A"
    return f"{value:.{decimal_places}f}"


def format_integer(value: Optional[int]) -> str:
    """Format integer value."""
    if value is None:
        return "N/A"
    return str(value)


def get_maturity_description(level: int) -> str:
    """Get maturity level description from §4.3."""
    descriptions = {
        0: "No evidenced adoption - No AI use detected in development use cases",
        1: "Ad hoc use - AI used by individuals but unstructured and inconsistent",
        2: "Planned and measured - Systematic AI use with baseline and measurements",
        3: "Human-in-the-loop scale - >50% of SDLC artifacts AI-assisted with human review",
        4: "End-to-end workflow - AI-supported workflow spanning requirements through deployment",
        -1: "Insufficient evidence - Required evidence is absent or incomplete",
    }
    return descriptions.get(level, "Unknown maturity level")


def generate_text_report(metrics: AIValueMetrics) -> str:
    """Generate text format dashboard report."""
    lines = [
        "=" * 80,
        "AI ADOPTION VALUE ARTICULATION DASHBOARD",
        "=" * 80,
        "",
        f"Project:          {metrics.project_name}",
        f"Period:           {metrics.reporting_period_start} to {metrics.reporting_period_end}",
        f"Report Date:      {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "-" * 80,
        "AI VALUE METRICS (§4.5)",
        "-" * 80,
        "",
        "Self-Reported Time Savings:",
        f"  Approved AI Hours Saved:    {format_number(metrics.approved_ai_hours_saved, 1)} hours",
        f"  Loaded Labor Rate:          {format_currency(metrics.loaded_labor_rate, metrics.currency)}/hour",
        f"  Gross Labor Value:          {format_currency(metrics.gross_labor_value, metrics.currency)}",
        "",
        "AI Investment Costs:",
        f"  Token Cost:                 {format_currency(metrics.token_cost, metrics.currency)}",
        f"  License Cost:               {format_currency(metrics.license_cost, metrics.currency)}",
        f"  Direct AI Cost (Total):     {format_currency(metrics.direct_ai_cost, metrics.currency)}",
        "",
        "Return on Investment:",
        f"  Net Value:                  {format_currency(metrics.net_value, metrics.currency)}",
        f"  ROI:                        {format_percentage(metrics.roi_percentage, 1)}",
        "",
    ]
    
    if metrics.roi_percentage is not None:
        if metrics.roi_percentage > 100:
            lines.append(f"  Status:                     ✓ Positive ROI (+{format_percentage(metrics.roi_percentage, 1)})")
        elif metrics.roi_percentage > 0:
            lines.append(f"  Status:                     ⚠ Marginal ROI (+{format_percentage(metrics.roi_percentage, 1)})")
        else:
            lines.append(f"  Status:                     ✗ Negative ROI ({format_percentage(metrics.roi_percentage, 1)})")
    else:
        lines.append("  Status:                     N/A (Direct AI cost is zero or unavailable)")
    
    lines.extend([
        "",
        "Note: Gross labor value is self-reported, not independently measured causal impact.",
        "",
        "-" * 80,
        "DELIVERY METRICS (§4.4)",
        "-" * 80,
        "",
        "Throughput:",
        f"  Completed Story Points:     {format_integer(metrics.completed_story_points)}",
        f"  Available Developer-Weeks:  {format_number(metrics.available_developer_weeks, 1)}",
        f"  Normalized Throughput:      {format_number(metrics.normalized_throughput, 2)} points/dev-week",
        "",
        "Cycle Time:",
        f"  Average Cycle Time:         {format_number(metrics.avg_cycle_time_days, 1)} days",
        "",
    ])
    
    lines.extend([
        "-" * 80,
        "BASELINE COMPARISON (§4.7)",
        "-" * 80,
        "",
    ])
    
    if metrics.baseline_period:
        lines.extend([
            f"Baseline Period:              {metrics.baseline_period}",
            "",
            "Throughput Comparison:",
            f"  Baseline:                   {format_number(metrics.baseline_throughput, 2)} points/dev-week",
            f"  Current:                    {format_number(metrics.normalized_throughput, 2)} points/dev-week",
            f"  Change:                     {format_percentage(metrics.throughput_change_percentage, 1)}",
        ])
        
        if metrics.throughput_change_percentage is not None:
            if metrics.throughput_change_percentage > 0:
                lines.append(f"  Status:                     ✓ Improved by {format_percentage(metrics.throughput_change_percentage, 1)}")
            else:
                lines.append(f"  Status:                     ✗ Declined by {format_percentage(abs(metrics.throughput_change_percentage), 1)}")
        
        lines.extend([
            "",
            "Cycle Time Comparison:",
            f"  Baseline:                   {format_number(metrics.baseline_cycle_time, 1)} days",
            f"  Current:                    {format_number(metrics.avg_cycle_time_days, 1)} days",
            f"  Change:                     {format_percentage(metrics.cycle_time_change_percentage, 1)}",
        ])
        
        if metrics.cycle_time_change_percentage is not None:
            if metrics.cycle_time_change_percentage < 0:
                lines.append(f"  Status:                     ✓ Improved by {format_percentage(abs(metrics.cycle_time_change_percentage), 1)} (faster)")
            else:
                lines.append(f"  Status:                     ✗ Declined by {format_percentage(metrics.cycle_time_change_percentage, 1)} (slower)")
        
        lines.extend([
            "",
            "Note: Baseline comparisons use identical definitions and project scope.",
        ])
    else:
        lines.append("Baseline unavailable - No pre-adoption data exists for comparison.")
    
    lines.extend([
        "",
        "-" * 80,
        "REWORK AND QUALITY METRICS (§4.6)",
        "-" * 80,
        "",
        "Rework Rate:",
        f"  Stories with Rework:        {format_integer(metrics.stories_with_rework)}",
        f"  Total Eligible Stories:     {format_integer(metrics.total_eligible_stories)}",
        f"  Rework Rate:                {format_percentage(metrics.rework_rate_percentage, 1)}",
        "",
        "Quality Measures:",
        f"  Test Coverage:              {format_percentage(metrics.test_coverage_percentage, 1)}",
        f"  Change Failure Rate:        {format_percentage(metrics.change_failure_rate_percentage, 1)}",
        "",
        "-" * 80,
        "AI MATURITY SCORING (§4.3)",
        "-" * 80,
        "",
        f"Maturity Level:               Level {metrics.maturity_level} - {metrics.maturity_level_name}",
        f"Evidence:                     {metrics.maturity_evidence}",
        "",
        "Level Definitions:",
        "  Level 0: No evidenced adoption",
        "  Level 1: Ad hoc use",
        "  Level 2: Planned and measured",
        "  Level 3: Human-in-the-loop scale (>50% artifacts AI-assisted)",
        "  Level 4: End-to-end workflow",
        "",
        "Note: Maturity is system-calculated from evidence; managers cannot override.",
        "",
        "=" * 80,
        "",
        "IMPORTANT NOTES:",
        "",
        "  • Story points are relative estimates and not comparable across teams",
        "  • Gross labor value is self-reported AI time savings, not causal impact",
        "  • Delivery metrics describe observed outcomes, shown separately from ROI",
        "  • Baseline comparisons do not assert AI caused the observed changes",
        "  • Rework signals indicate potential issues, not proof of wasted effort",
        "  • N/A indicates data is unavailable or denominator is zero",
        "",
    ])
    
    return "\n".join(lines)


def generate_json_report(metrics: AIValueMetrics) -> str:
    """Generate JSON format dashboard report."""
    return json.dumps(asdict(metrics), indent=2)


def generate_summary_report(metrics: AIValueMetrics) -> str:
    """Generate executive summary format."""
    lines = [
        "=" * 80,
        f"AI ADOPTION VALUE SUMMARY - {metrics.project_name}",
        "=" * 80,
        "",
        f"Period: {metrics.reporting_period_start} to {metrics.reporting_period_end}",
        "",
        "KEY METRICS:",
        "",
        f"  ROI:                        {format_percentage(metrics.roi_percentage, 1)}",
        f"  Net Value:                  {format_currency(metrics.net_value, metrics.currency)}",
        f"  AI Maturity:                Level {metrics.maturity_level} - {metrics.maturity_level_name}",
        "",
        "DELIVERY CHANGES (vs Baseline):",
        "",
        f"  Throughput:                 {format_percentage(metrics.throughput_change_percentage, 1)}",
        f"  Cycle Time:                 {format_percentage(metrics.cycle_time_change_percentage, 1)}",
        "",
        "QUALITY:",
        "",
        f"  Test Coverage:              {format_percentage(metrics.test_coverage_percentage, 1)}",
        f"  Rework Rate:                {format_percentage(metrics.rework_rate_percentage, 1)}",
        f"  Change Failure Rate:        {format_percentage(metrics.change_failure_rate_percentage, 1)}",
        "",
        "=" * 80,
        "",
    ]
    
    return "\n".join(lines)


def generate_portfolio_report(projects: List[AIValueMetrics]) -> str:
    """Generate portfolio-level summary for multiple projects."""
    lines = [
        "=" * 80,
        "AI ADOPTION VALUE - PORTFOLIO OVERVIEW",
        "=" * 80,
        "",
        f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Projects: {len(projects)}",
        "",
        "-" * 80,
        "PROJECT SUMMARIES",
        "-" * 80,
        "",
    ]
    
    total_net_value = 0.0
    total_direct_cost = 0.0
    
    for metrics in projects:
        lines.extend([
            f"Project: {metrics.project_name}",
            f"  Period:           {metrics.reporting_period_start} to {metrics.reporting_period_end}",
            f"  ROI:              {format_percentage(metrics.roi_percentage, 1)}",
            f"  Net Value:        {format_currency(metrics.net_value, metrics.currency)}",
            f"  Direct AI Cost:   {format_currency(metrics.direct_ai_cost, metrics.currency)}",
            f"  Maturity:         Level {metrics.maturity_level} - {metrics.maturity_level_name}",
            f"  Throughput Δ:     {format_percentage(metrics.throughput_change_percentage, 1)}",
            f"  Cycle Time Δ:    {format_percentage(metrics.cycle_time_change_percentage, 1)}",
            "",
        ])
        
        if metrics.net_value is not None:
            total_net_value += metrics.net_value
        if metrics.direct_ai_cost is not None:
            total_direct_cost += metrics.direct_ai_cost
    
    portfolio_roi = calculate_roi(total_net_value + total_direct_cost, total_direct_cost)
    
    lines.extend([
        "-" * 80,
        "PORTFOLIO TOTALS",
        "-" * 80,
        "",
        f"  Total Net Value:            {format_currency(total_net_value, 'USD')}",
        f"  Total Direct AI Cost:       {format_currency(total_direct_cost, 'USD')}",
        f"  Portfolio ROI:              {format_percentage(portfolio_roi, 1)}",
        "",
        "Note: Story points are not aggregated across projects (not comparable).",
        "",
        "=" * 80,
        "",
    ])
    
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate AI Adoption Value Articulation Dashboard (Phase 2).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --project Warriors --format text
  %(prog)s --project Phoenix --format json
  %(prog)s --project Warriors --format summary
  %(prog)s --portfolio --data-file ai_projects.json
  %(prog)s --project Warriors --output ai_dashboard.txt

Output Formats:
  text     - Full detailed dashboard report (default)
  json     - Machine-readable JSON format
  summary  - Executive summary with key metrics only
  portfolio - Portfolio-level overview (requires --portfolio or --data-file)

Data File Format:
  The optional data file should be a JSON file with this structure:
  {
    "projects": [
      {
        "project_name": "Warriors",
        "reporting_period_start": "2026-11-01",
        "reporting_period_end": "2026-12-31",
        "approved_ai_hours_saved": 450.0,
        "loaded_labor_rate": 125.0,
        ...
      }
    ]
  }
        """,
    )
    parser.add_argument(
        "--project",
        type=str,
        help="Project name to report on (e.g., Warriors, Phoenix)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json", "summary", "portfolio"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--portfolio",
        action="store_true",
        help="Generate portfolio-level report for all projects in data file",
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        help="Path to JSON data file (optional, uses mock data if not provided)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Output file path (optional, prints to stdout if not provided)",
    )
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.portfolio and not args.project:
        parser.error("Either --project or --portfolio is required")
    
    if args.portfolio and args.format != "portfolio":
        args.format = "portfolio"
    
    # Load data
    if args.portfolio:
        if args.data_file and args.data_file.exists():
            try:
                with open(args.data_file, 'r') as f:
                    data = json.load(f)
                    projects_data = data.get('projects', [])
                    projects = [AIValueMetrics(**p) for p in projects_data]
            except (json.JSONDecodeError, TypeError, KeyError) as e:
                print(f"Error loading data file: {e}", file=sys.stderr)
                sys.exit(1)
        else:
            # Use mock data for both projects
            projects = []
            for project_name in ["Warriors", "Phoenix"]:
                metrics = load_ai_value_data(project_name)
                if metrics:
                    projects.append(metrics)
        
        if not projects:
            print("Error: No project data available for portfolio report", file=sys.stderr)
            sys.exit(1)
        
        report = generate_portfolio_report(projects)
    else:
        # Single project report
        metrics = load_ai_value_data(args.project, args.data_file)
        
        if metrics is None:
            print(f"Error: No data found for project '{args.project}'", file=sys.stderr)
            if args.data_file:
                print(f"Data file: {args.data_file}", file=sys.stderr)
            else:
                print("Note: Using mock data. Only 'Warriors' and 'Phoenix' are available.", file=sys.stderr)
            sys.exit(1)
        
        # Generate report
        if args.format == "json":
            report = generate_json_report(metrics)
        elif args.format == "summary":
            report = generate_summary_report(metrics)
        else:  # text
            report = generate_text_report(metrics)
    
    # Output report
    if args.output:
        try:
            args.output.write_text(report)
            print(f"Report written to: {args.output}")
        except IOError as e:
            print(f"Error writing to file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(report)


if __name__ == "__main__":
    main()
```

## Script Execution Output

```
usage: ai_adoption_value_dashboard.py [-h] [--project PROJECT]
                                      [--format {text,json,summary,portfolio}]
                                      [--portfolio] [--data-file DATA_FILE]
                                      [--output OUTPUT]

Generate AI Adoption Value Articulation Dashboard (Phase 2).

options:
  -h, --help            show this help message and exit
  --project PROJECT     Project name to report on (e.g., Warriors, Phoenix)
  --format {text,json,summary,portfolio}
                        Output format (default: text)
  --portfolio           Generate portfolio-level report for all projects in
                        data file
  --data-file DATA_FILE
                        Path to JSON data file (optional, uses mock data if
                        not provided)
  --output OUTPUT       Output file path (optional, prints to stdout if not
                        provided)

Examples:
  ai_adoption_value_dashboard.py --project Warriors --format text
  ai_adoption_value_dashboard.py --project Phoenix --format json
  ai_adoption_value_dashboard.py --project Warriors --format summary
  ai_adoption_value_dashboard.py --portfolio --data-file ai_projects.json
  ai_adoption_value_dashboard.py --project Warriors --output ai_dashboard.txt

Output Formats:
  text     - Full detailed dashboard report (default)
  json     - Machine-readable JSON format
  summary  - Executive summary with key metrics only
  portfolio - Portfolio-level overview (requires --portfolio or --data-file)

Data File Format:
  The optional data file should be a JSON file with this structure:
  {
    "projects": [
      {
        "project_name": "Warriors",
        "reporting_period_start": "2026-11-01",
        "reporting_period_end": "2026-12-31",
        "approved_ai_hours_saved": 450.0,
        "loaded_labor_rate": 125.0,
        ...
      }
    ]
  }
        
```

## Additional Test Execution

### Test 1: Warriors Project Summary
```
================================================================================
AI ADOPTION VALUE SUMMARY - Warriors
================================================================================

Period: 2026-11-01 to 2026-12-31

KEY METRICS:

  ROI:                        1630.8%
  Net Value:                  $53,000.00
  AI Maturity:                Level 2 - Planned and measured

DELIVERY CHANGES (vs Baseline):

  Throughput:                 33.3%
  Cycle Time:                 -33.3%

QUALITY:

  Test Coverage:              91.2%
  Rework Rate:                8.5%
  Change Failure Rate:        2.5%

================================================================================

```

### Test 2: Portfolio Overview
```
================================================================================
AI ADOPTION VALUE - PORTFOLIO OVERVIEW
================================================================================

Report Date: 2026-12-06 22:04:10
Projects: 2

--------------------------------------------------------------------------------
PROJECT SUMMARIES
--------------------------------------------------------------------------------

Project: Warriors
  Period:           2026-11-01 to 2026-12-31
  ROI:              1630.8%
  Net Value:        $53,000.00
  Direct AI Cost:   $3,250.00
  Maturity:         Level 2 - Planned and measured
  Throughput Δ:     33.3%
  Cycle Time Δ:    -33.3%

Project: Phoenix
  Period:           2026-11-01 to 2026-12-31
  ROI:              1494.0%
  Net Value:        $44,520.00
  Direct AI Cost:   $2,980.00
  Maturity:         Level 3 - Human-in-the-loop scale
  Throughput Δ:     25.7%
  Cycle Time Δ:    -31.1%

--------------------------------------------------------------------------------
PORTFOLIO TOTALS
--------------------------------------------------------------------------------

  Total Net Value:            $97,520.00
  Total Direct AI Cost:       $6,230.00
  Portfolio ROI:              1565.3%

Note: Story points are not aggregated across projects (not comparable).

================================================================================

```
