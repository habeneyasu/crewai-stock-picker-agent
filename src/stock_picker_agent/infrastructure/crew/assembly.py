"""Crew composition primitives for the first implementation slice."""

from dataclasses import dataclass
from pathlib import Path

import yaml

from stock_picker_agent.domain.entities import StockCandidate


@dataclass(frozen=True, slots=True)
class CrewConfig:
    """Minimal runtime configuration loaded from YAML files."""

    agents: list[dict]
    tasks: list[dict]


class CrewAssembly:
    """Assemble config and seed candidate data for stock selection."""

    def __init__(self, config_dir: Path) -> None:
        self._config_dir = config_dir

    def build(self) -> CrewConfig:
        """Build a minimal crew config object."""
        agents_path = self._config_dir / "agents.yaml"
        tasks_path = self._config_dir / "tasks.yaml"
        with agents_path.open("r", encoding="utf-8") as f:
            agents = yaml.safe_load(f) or {}
        with tasks_path.open("r", encoding="utf-8") as f:
            tasks = yaml.safe_load(f) or {}
        return CrewConfig(agents=agents.get("agents", []), tasks=tasks.get("tasks", []))

    @staticmethod
    def trending_candidates_for_sector(sector: str) -> list[StockCandidate]:
        """Return deterministic seed candidates until live tools are integrated."""
        normalized_sector = sector.strip().lower()
        if normalized_sector == "technology":
            return [
                StockCandidate("NVDA", "NVIDIA Corp.", 9.2, 6.8, 5.2),
                StockCandidate("MSFT", "Microsoft Corp.", 8.1, 7.5, 3.9),
                StockCandidate("GOOGL", "Alphabet Inc.", 7.4, 8.2, 4.1),
            ]
        return [
            StockCandidate("SPY", "SPDR S&P 500 ETF Trust", 6.5, 6.1, 2.5),
            StockCandidate("VTI", "Vanguard Total Stock Market ETF", 6.2, 6.0, 2.2),
            StockCandidate("QQQ", "Invesco QQQ Trust", 6.8, 5.5, 3.1),
        ]

