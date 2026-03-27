"""Domain service contracts and implementations."""

from abc import ABC, abstractmethod

from stock_picker_agent.domain.entities import StockCandidate


class StockSelectionPolicy(ABC):
    """Contract for stock selection decision logic."""

    @abstractmethod
    def select_best(self, candidates: list[StockCandidate]) -> StockCandidate:
        """Select the best stock candidate from a non-empty list."""


class WeightedScoreSelectionPolicy(StockSelectionPolicy):
    """Select best stock using a deterministic weighted score."""

    def select_best(self, candidates: list[StockCandidate]) -> StockCandidate:
        if not candidates:
            raise ValueError("candidates must not be empty")
        return max(candidates, key=self._total_score)

    @staticmethod
    def _total_score(candidate: StockCandidate) -> float:
        return (
            (candidate.momentum_score * 0.5)
            + (candidate.value_score * 0.4)
            - (candidate.risk_score * 0.3)
        )

