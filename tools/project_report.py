"""Generate project progress report for a given sprint."""

import argparse
import json
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional


@dataclass
class SprintMetrics:
    """Sprint metrics for project reporting."""

    sprint_number: int
    sprint_start: str
    sprint_end: str
    team_name: str
    
    # Progress vs Plan
    committed_points: Optional[int]
    completed_points: Optional[int]
    added_points: Optional[int]
    removed_points: Optional[int]
    carryover_points: Optional[int]
    
    # Quality Metrics
    line_coverage: Optional[float]
    production_defects: Optional[int]
    total_defects: Optional[int]
    
    # Technical Debt
    debt_items_identified: Optional[int]
    debt_items_resolved: Optional[int]
    
    # Cycle Time
    avg_cycle_time_days: Optional[float]


def load_sprint_data(sprint_number: int, data_file: Optional[Path] = None) -> Optional[SprintMetrics]:
    """Load sprint data from JSON file or return mock data for demonstration."""
    if data_file and data_file.exists():
        try:
            with open(data_file, 'r') as f:
                data = json.load(f)
                sprints = data.get('sprints', [])
                for sprint in sprints:
                    if sprint.get('sprint_number') == sprint_number:
                        return SprintMetrics(**sprint)
        except (json.JSONDecodeError, TypeError, KeyError) as e:
            print(f"Warning: Error loading data file: {e}", file=sys.stderr)
            return None
    
    # Return mock data for demonstration
    if sprint_number == 1:
        return SprintMetrics(
            sprint_number=1,
            sprint_start="2026-11-16",
            sprint_end="2026-11-30",
            team_name="Warriors",
            committed_points=32,
            completed_points=28,
            added_points=5,
            removed_points=2,
            carryover_points=4,
            line_coverage=87.5,
            production_defects=0,
            total_defects=8,
            debt_items_identified=3,
            debt_items_resolved=1,
            avg_cycle_time_days=3.2,
        )
    elif sprint_number == 2:
        return SprintMetrics(
            sprint_number=2,
            sprint_start="2026-12-01",
            sprint_end="2026-12-15",
            team_name="Warriors",
            committed_points=35,
            completed_points=32,
            added_points=3,
            removed_points=1,
            carryover_points=4,
            line_coverage=91.2,
            production_defects=1,
            total_defects=6,
            debt_items_identified=2,
            debt_items_resolved=2,
            avg_cycle_time_days=2.8,
        )
    else:
        return None


def calculate_progress_percentage(completed: Optional[int], committed: Optional[int]) -> Optional[float]:
    """Calculate progress vs plan percentage."""
    if completed is None or committed is None or committed == 0:
        return None
    return (completed / committed) * 100


def calculate_defect_leakage(production: Optional[int], total: Optional[int]) -> Optional[float]:
    """Calculate defect leakage percentage."""
    if production is None or total is None or total == 0:
        return None
    return (production / total) * 100


def format_metric(value: Optional[float], suffix: str = "", decimal_places: int = 1) -> str:
    """Format a metric value with optional suffix."""
    if value is None:
        return "N/A"
    return f"{value:.{decimal_places}f}{suffix}"


def format_integer(value: Optional[int]) -> str:
    """Format an integer metric value."""
    if value is None:
        return "N/A"
    return str(value)


def generate_report(metrics: SprintMetrics, format_type: str = "text") -> str:
    """Generate project progress report in specified format."""
    if format_type == "json":
        return json.dumps(metrics.__dict__, indent=2)
    
    # Text format
    progress_pct = calculate_progress_percentage(metrics.completed_points, metrics.committed_points)
    defect_leakage = calculate_defect_leakage(metrics.production_defects, metrics.total_defects)
    
    lines = [
        "=" * 70,
        f"PROJECT PROGRESS REPORT - SPRINT {metrics.sprint_number}",
        "=" * 70,
        "",
        f"Team:           {metrics.team_name}",
        f"Sprint Period:  {metrics.sprint_start} to {metrics.sprint_end}",
        f"Report Date:    {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "-" * 70,
        "DELIVERY METRICS",
        "-" * 70,
        "",
        "Progress vs Plan:",
        f"  Committed:    {format_integer(metrics.committed_points)} story points",
        f"  Completed:    {format_integer(metrics.completed_points)} story points",
        f"  Progress:     {format_metric(progress_pct, '%', 1)}",
        "",
        "Scope Changes:",
        f"  Added:        {format_integer(metrics.added_points)} story points",
        f"  Removed:      {format_integer(metrics.removed_points)} story points",
        f"  Carryover:    {format_integer(metrics.carryover_points)} story points",
        "",
        "Cycle Time:",
        f"  Average:      {format_metric(metrics.avg_cycle_time_days, ' days', 1)}",
        "",
        "-" * 70,
        "QUALITY METRICS",
        "-" * 70,
        "",
        "Test Coverage:",
        f"  Line Coverage: {format_metric(metrics.line_coverage, '%', 1)}",
        f"  Target:        >90.0%",
    ]
    
    if metrics.line_coverage is not None:
        if metrics.line_coverage >= 90.0:
            lines.append("  Status:        ✓ Target met")
        else:
            lines.append(f"  Status:        ✗ Below target by {90.0 - metrics.line_coverage:.1f}%")
    else:
        lines.append("  Status:        Coverage data unavailable")
    
    lines.extend([
        "",
        "Defect Leakage:",
        f"  Production:    {format_integer(metrics.production_defects)} defects",
        f"  Total:         {format_integer(metrics.total_defects)} defects",
        f"  Leakage:       {format_metric(defect_leakage, '%', 1)}",
        f"  Target:        <1.0%",
    ])
    
    if defect_leakage is not None:
        if defect_leakage < 1.0:
            lines.append("  Status:        ✓ Target met")
        else:
            lines.append(f"  Status:        ✗ Above target by {defect_leakage - 1.0:.1f}%")
    else:
        lines.append("  Status:        Defect data unavailable")
    
    lines.extend([
        "",
        "-" * 70,
        "TECHNICAL DEBT",
        "-" * 70,
        "",
        f"  Identified:    {format_integer(metrics.debt_items_identified)} items",
        f"  Resolved:      {format_integer(metrics.debt_items_resolved)} items",
        "",
        "=" * 70,
        "",
        "Notes:",
        "  - Story points are relative estimates within the team",
        "  - Defect leakage = production defects / total defects",
        "  - N/A indicates data is unavailable for this sprint",
        "",
    ])
    
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate project progress report for a given sprint.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --sprint 1
  %(prog)s --sprint 2 --format json
  %(prog)s --sprint 1 --data-file sprints.json
  %(prog)s --sprint 1 --output report.txt

Data File Format:
  The optional data file should be a JSON file with this structure:
  {
    "sprints": [
      {
        "sprint_number": 1,
        "sprint_start": "2026-11-16",
        "sprint_end": "2026-11-30",
        "team_name": "Warriors",
        "committed_points": 32,
        "completed_points": 28,
        ...
      }
    ]
  }
        """,
    )
    parser.add_argument(
        "--sprint",
        type=int,
        required=True,
        help="Sprint number to report on",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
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
    
    if args.sprint <= 0:
        parser.error("Sprint number must be a positive integer")
    
    # Load sprint data
    metrics = load_sprint_data(args.sprint, args.data_file)
    
    if metrics is None:
        print(f"Error: No data found for sprint {args.sprint}", file=sys.stderr)
        if args.data_file:
            print(f"Data file: {args.data_file}", file=sys.stderr)
        else:
            print("Note: Using mock data. Only sprints 1 and 2 are available.", file=sys.stderr)
        sys.exit(1)
    
    # Generate report
    report = generate_report(metrics, args.format)
    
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
