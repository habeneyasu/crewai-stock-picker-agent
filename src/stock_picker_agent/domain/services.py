"""Domain service contracts."""


class StockSelectionPolicy:
    """Contract for stock selection decision logic."""

    def select_best(self) -> str:
        """Select the best stock candidate identifier."""
        raise NotImplementedError("Implement stock selection policy.")

