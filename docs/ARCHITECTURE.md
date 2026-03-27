# Architecture

## Design Principles
- Use clean architecture boundaries for maintainability.
- Keep business rules independent from frameworks and providers.
- Keep agent behavior declarative through configuration.

## Layering
- `domain`: core entities and domain services.
- `application`: use cases coordinating domain workflows.
- `infrastructure`: framework/tool integrations (CrewAI, notifications, search).
- `interfaces`: delivery layer (CLI/API entrypoints).
- `config`: agent/task definitions and runtime wiring metadata.

## Naming Standards
- Package names: lowercase snake_case.
- Class names: PascalCase.
- Use-case modules: verb_noun style (example: `run_stock_selection.py`).
- Provider modules: capability-focused (example: `push_notification_provider.py`).

