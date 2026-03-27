"""CLI entrypoint."""

import argparse
from pathlib import Path

from stock_picker_agent.application.use_cases.run_stock_selection import run_stock_selection


def main() -> None:
    """Run CLI entrypoint."""
    parser = argparse.ArgumentParser(description="Run stock picker first feature slice.")
    parser.add_argument("--sector", default="Technology", help="Target sector to evaluate.")
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory where decision artifacts are written.",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[3]
    decision = run_stock_selection(
        sector=args.sector,
        project_root=project_root,
        output_dir=project_root / args.output_dir,
    )
    print(f"Selected {decision.selected_symbol} for sector '{decision.sector}'.")

