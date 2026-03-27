"""CLI entrypoint."""

import argparse
from pathlib import Path
import sys

from stock_picker_agent.application.settings import AppSettings
from stock_picker_agent.application.use_cases.run_stock_selection import run_stock_selection


def main() -> None:
    """Run stock picker workflow."""
    parser = argparse.ArgumentParser(description="Run stock picker workflow.")
    parser.add_argument("--sector", default=None, help="Target sector to evaluate.")
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory where decision artifacts are written.",
    )
    parser.add_argument(
        "--enable-crewai",
        action="store_true",
        help="Enable CrewAI kickoff (requires OPENAI_API_KEY).",
    )
    parser.add_argument(
        "--disable-serper",
        action="store_true",
        help="Disable Serper discovery and use deterministic fallback candidates.",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[3]
    settings = AppSettings.from_env(project_root=project_root)
    if args.enable_crewai or args.disable_serper or args.output_dir:
        settings = AppSettings(
            openai_api_key=settings.openai_api_key,
            serper_api_key=settings.serper_api_key,
            enable_crewai=args.enable_crewai or settings.enable_crewai,
            enable_serper=(not args.disable_serper) and settings.enable_serper,
            default_sector=settings.default_sector,
            default_output_dir=project_root / (args.output_dir or settings.default_output_dir),
        )

    sector = args.sector or settings.default_sector
    if not sector or not sector.strip():
        print("Error: sector must not be empty.", file=sys.stderr)
        sys.exit(2)

    decision = run_stock_selection(
        sector=sector,
        project_root=project_root,
        output_dir=settings.default_output_dir,
        settings=settings,
    )
    print(f"Selected {decision.selected_symbol} for sector '{decision.sector}'.")

