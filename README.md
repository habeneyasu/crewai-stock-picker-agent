# CrewAI Stock Picker Agent

Python framework project that evaluates sector candidates and produces a structured stock-picking decision using a clean architecture and CrewAI-ready orchestration.

## Business Value

- Accelerates first-pass investment screening for a target sector.
- Standardizes decision outputs for repeatable review.
- Supports local deterministic mode for fast iteration and demos.
- Supports optional live discovery/orchestration for production-like workflows.

## Capability Overview

- **Stock Selection (primary)**
  - discover sector candidates (Serper optional)
  - score candidates via weighted policy
  - select best candidate with rationale
  - persist decision artifacts
- **CrewAI Orchestration (optional)**
  - build crew from YAML agent/task definitions
  - kickoff CrewAI flow when enabled

## Architecture

- `src/stock_picker_agent/interfaces/cli.py`: CLI entrypoint and runtime flags
- `src/stock_picker_agent/application/settings.py`: environment-driven runtime settings
- `src/stock_picker_agent/application/use_cases/run_stock_selection.py`: workflow orchestration
- `src/stock_picker_agent/domain/entities.py`: domain entities and validation
- `src/stock_picker_agent/domain/services.py`: selection policy and rationale logic
- `src/stock_picker_agent/infrastructure/crew/assembly.py`: CrewAI assembly + candidate preparation
- `src/stock_picker_agent/infrastructure/market_data/serper_market_intelligence.py`: Serper integration
- `src/stock_picker_agent/infrastructure/notifications/push_notification_provider.py`: notification adapter
- `src/stock_picker_agent/config/agents.yaml`: agent definitions
- `src/stock_picker_agent/config/tasks.yaml`: task definitions

## Configuration

Environment variables (explicit, fail-fast when enabled):
- `STOCK_PICKER_ENABLE_CREWAI` (default: `false`) → requires `OPENAI_API_KEY`
- `STOCK_PICKER_ENABLE_SERPER` (default: `false`) → requires `SERPER_API_KEY`
- `STOCK_PICKER_DEFAULT_SECTOR` (default: `Technology`)
- `STOCK_PICKER_OUTPUT_DIR` (default: `output`)

Optional provider credentials:
- `OPENAI_API_KEY`
- `SERPER_API_KEY`

CLI flags (override env at runtime):
- `--sector <name>`
- `--output-dir <path>`
- `--enable-crewai`
- `--disable-serper`

## Run with uv

```bash
uv sync
uv run stock-picker --sector Technology --output-dir output
```

Outputs (in output dir):
- `decision.json` (structured result)
- `decision.md` (human-readable summary)
- `notification.log` (notification record)

## Validation Workflow

1. Run deterministic flow without external keys.
2. Confirm `decision.json`, `decision.md`, and `notification.log` are generated.
3. Enable Serper and re-run to validate live symbol discovery.
4. Enable CrewAI and re-run to validate optional crew kickoff path.
5. Run test suite:

```bash
uv run pytest -q
```

## Security and Governance

- Keep credentials in environment variables or a secrets manager.
- Do not commit API keys to source control.
- Use deterministic mode in restricted/offline environments.
- Review generated decisions before any real investment action.

## Project Structure

```text
src/stock_picker_agent/
  application/
  domain/
  infrastructure/
  interfaces/
  config/
tests/
  unit/
  integration/
```
