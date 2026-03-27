from stock_picker_agent.domain.entities import StockCandidate
from stock_picker_agent.domain.services import WeightedScoreSelectionPolicy


def test_weighted_policy_selects_highest_score_candidate() -> None:
    candidates = [
        StockCandidate("AAA", "A Corp", 7.0, 6.0, 4.0),
        StockCandidate("BBB", "B Corp", 8.0, 7.0, 3.0),
        StockCandidate("CCC", "C Corp", 6.5, 8.0, 2.5),
    ]
    selected = WeightedScoreSelectionPolicy().select_best(candidates)
    assert selected.symbol == "BBB"

