"""Use case for running stock selection."""

from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path

from stock_picker_agent.application.settings import AppSettings
from stock_picker_agent.domain.entities import SelectionDecision
from stock_picker_agent.domain.services import WeightedScoreSelectionPolicy
from stock_picker_agent.infrastructure.crew.assembly import CrewAssembly
from stock_picker_agent.infrastructure.notifications.push_notification_provider import (
    PushNotificationProvider,
)


def run_stock_selection(
    sector: str,
    project_root: Path,
    output_dir: Path,
    settings: AppSettings | None = None,
) -> SelectionDecision:
    """Execute the stock selection workflow and persist artifacts."""
    app_settings = settings or AppSettings.from_env(project_root=project_root)
    app_settings.validate()
    output_dir.mkdir(parents=True, exist_ok=True)
    assembly = CrewAssembly(project_root / "src" / "stock_picker_agent" / "config")
    crew = assembly.build_crew()
    if crew is not None and app_settings.enable_crewai:
        crew.kickoff(inputs={"sector": sector})

    candidates = assembly.discover_candidates(sector)
    selected = WeightedScoreSelectionPolicy().select_best(candidates)
    decision = SelectionDecision(
        sector=sector,
        selected_symbol=selected.symbol,
        selected_company_name=selected.company_name,
        rationale="Selected using weighted momentum/value/risk scoring.",
    )
    _write_artifacts(decision=decision, output_dir=output_dir)
    PushNotificationProvider(output_dir=output_dir).send(
        f"{datetime.now(timezone.utc).isoformat()} selected {selected.symbol} for {sector}"
    )
    return decision


def _write_artifacts(decision: SelectionDecision, output_dir: Path) -> None:
    decision_json = output_dir / "decision.json"
    decision_md = output_dir / "decision.md"
    with decision_json.open("w", encoding="utf-8") as f:
        json.dump(asdict(decision), f, indent=2)
    with decision_md.open("w", encoding="utf-8") as f:
        f.write(f"# Stock Selection Decision\n\n")
        f.write(f"- Sector: {decision.sector}\n")
        f.write(f"- Selected: {decision.selected_symbol} ({decision.selected_company_name})\n")
        f.write(f"- Rationale: {decision.rationale}\n")

