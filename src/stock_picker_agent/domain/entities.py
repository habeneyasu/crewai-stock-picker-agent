"""Domain entities."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class StockCandidate:
    """Represents a company considered for selection."""

    symbol: str
    company_name: str
    momentum_score: float
    value_score: float
    risk_score: float


@dataclass(frozen=True, slots=True)
class SelectionDecision:
    """Final stock selection decision."""

    sector: str
    selected_symbol: str
    selected_company_name: str
    rationale: str

