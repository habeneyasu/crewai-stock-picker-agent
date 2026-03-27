# CrewAI Stock Picker Agent

Professional scaffold for a CrewAI-based stock selection system.

## Project Layout

```
crewai-stock-picker-agent/
├── docs/
│   └── ARCHITECTURE.md
├── src/stock_picker_agent/
│   ├── application/
│   │   └── use_cases/
│   │       └── run_stock_selection.py
│   ├── domain/
│   │   ├── entities.py
│   │   └── services.py
│   ├── infrastructure/
│   │   ├── crew/
│   │   │   └── assembly.py
│   │   └── notifications/
│   │       └── push_notification_provider.py
│   ├── interfaces/
│   │   └── cli.py
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   └── __init__.py
├── tests/
│   ├── integration/
│   └── unit/
├── .gitignore
└── pyproject.toml
```

## Standards

- Domain-first separation: `domain`, `application`, `infrastructure`, `interfaces`.
- Config-driven orchestration via YAML under `config/`.
- Clear boundary between orchestration logic and provider integrations.

## First Implemented Features

- Deterministic stock selection policy with weighted scoring.
- YAML-based CrewAI assembly for agents and tasks.
- Serper-backed ticker discovery (`SERPER_API_KEY`) with deterministic fallback.
- CLI entrypoint to run stock selection by sector.
- Artifact generation in `output/`:
  - `decision.json`
  - `decision.md`
  - `notification.log`

Run locally:

```bash
python -m stock_picker_agent.interfaces.cli --sector Technology --output-dir output
```

To enable full CrewAI execution, set `OPENAI_API_KEY`.


