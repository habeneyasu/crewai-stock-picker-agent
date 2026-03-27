"""Serper-backed market intelligence discovery."""

from __future__ import annotations

import os
import re
import time

import requests


class SerperMarketIntelligence:
    """Discover public companies for a sector using Serper search."""

    _SYMBOL_PATTERN = re.compile(r"\(([A-Z]{1,5})\)")

    def __init__(self, api_key: str | None = None) -> None:
        self._api_key = api_key or os.getenv("SERPER_API_KEY", "")

    @property
    def enabled(self) -> bool:
        return bool(self._api_key)

    def discover_symbols(self, sector: str, limit: int = 5) -> list[str]:
        """Discover candidate symbols from recent web context."""
        if not self.enabled:
            return []
        query = f"top publicly traded {sector} companies with stock ticker"
        payload = self._request_with_retries(query=query)
        organic_results = payload.get("organic", [])
        raw_text = " ".join(
            f"{item.get('title', '')} {item.get('snippet', '')}" for item in organic_results
        )

        discovered: list[str] = []
        for symbol in self._SYMBOL_PATTERN.findall(raw_text):
            if symbol not in discovered:
                discovered.append(symbol)
            if len(discovered) >= limit:
                break
        return discovered

    def _request_with_retries(self, query: str) -> dict:
        last_exc: Exception | None = None
        for attempt in range(3):
            try:
                response = requests.post(
                    "https://google.serper.dev/search",
                    headers={"X-API-KEY": self._api_key, "Content-Type": "application/json"},
                    json={"q": query, "num": 10},
                    timeout=15,
                )
                response.raise_for_status()
                return response.json()
            except Exception as exc:  # pragma: no cover - network variability
                last_exc = exc
                time.sleep(0.5 * (attempt + 1))
        raise RuntimeError(f"Serper request failed after retries: {last_exc}") from last_exc
