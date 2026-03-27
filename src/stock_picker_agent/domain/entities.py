"""Domain entities."""


class StockCandidate:
    """Represents a company considered for selection."""

    def __init__(self, symbol: str) -> None:
        self.symbol = symbol

