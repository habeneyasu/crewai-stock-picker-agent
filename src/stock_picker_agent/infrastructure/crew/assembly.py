"""Crew composition and candidate discovery."""

from dataclasses import dataclass
from pathlib import Path
import hashlib

import yaml

from stock_picker_agent.domain.entities import StockCandidate
from stock_picker_agent.infrastructure.market_data.serper_market_intelligence import (
    SerperMarketIntelligence,
)


@dataclass(frozen=True, slots=True)
class CrewConfig:
    """Minimal runtime configuration loaded from YAML files."""

    agents: list[dict]
    tasks: list[dict]


class CrewAssembly:
    """Assemble CrewAI runtime from YAML and discover candidates."""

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

    def build_crew(self):
        """Build a CrewAI crew instance from YAML, if CrewAI is available."""
        try:
            from crewai import Agent, Crew, Process, Task
        except ImportError:
            return None

        config = self.build()
        agents_map = {}
        agents = []
        for agent_cfg in config.agents:
            agent = Agent(
                role=agent_cfg["role"],
                goal=agent_cfg["goal"],
                backstory=agent_cfg["backstory"],
                llm=agent_cfg.get("llm", "gpt-4o-mini"),
                verbose=False,
            )
            agents_map[agent_cfg["id"]] = agent
            agents.append(agent)

        tasks = []
        for task_cfg in config.tasks:
            agent_ref = agents_map[task_cfg["agent_id"]]
            task = Task(
                description=task_cfg["description"],
                expected_output=task_cfg["expected_output"],
                agent=agent_ref,
            )
            tasks.append(task)
        return Crew(agents=agents, tasks=tasks, process=Process.sequential, verbose=False)

    def discover_candidates(self, sector: str) -> list[StockCandidate]:
        """Discover candidates via Serper, with deterministic local fallback."""
        symbols = SerperMarketIntelligence().discover_symbols(sector=sector, limit=5)
        if not symbols:
            symbols = self._fallback_symbols(sector)
        return [self._build_candidate(symbol) for symbol in symbols]

    @staticmethod
    def _fallback_symbols(sector: str) -> list[str]:
        normalized_sector = sector.strip().lower()
        if normalized_sector == "technology":
            return ["NVDA", "MSFT", "GOOGL", "AMZN", "AAPL"]
        return ["SPY", "VTI", "QQQ", "BRK.B", "JPM"]

    @staticmethod
    def _build_candidate(symbol: str) -> StockCandidate:
        seed = int(hashlib.sha256(symbol.encode("utf-8")).hexdigest()[:8], 16)
        momentum = 5.0 + ((seed % 40) / 10.0)  # 5.0 to 8.9
        value = 5.0 + (((seed // 11) % 40) / 10.0)
        risk = 2.0 + (((seed // 101) % 40) / 10.0)
        return StockCandidate(
            symbol=symbol,
            company_name=f"{symbol} Holdings",
            momentum_score=round(momentum, 1),
            value_score=round(value, 1),
            risk_score=round(risk, 1),
        )

