from pathlib import Path

from stock_picker_agent.application.use_cases.run_stock_selection import run_stock_selection


def test_run_stock_selection_writes_output_files(tmp_path: Path) -> None:
    decision = run_stock_selection(
        sector="Technology",
        project_root=Path(__file__).resolve().parents[2],
        output_dir=tmp_path / "output",
    )
    assert decision.selected_symbol
    assert (tmp_path / "output" / "decision.json").exists()
    assert (tmp_path / "output" / "decision.md").exists()
    assert (tmp_path / "output" / "notification.log").exists()

