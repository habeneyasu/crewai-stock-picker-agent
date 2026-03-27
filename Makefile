UV?=uv

.PHONY: setup test run lint

setup:
	$(UV) sync

test:
	$(UV) run pytest -q

run:
	$(UV) run stock-picker --sector Technology --output-dir output

