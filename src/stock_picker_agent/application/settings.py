"""Centralized runtime settings and validation."""

from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path


def _to_bool(value: str | None, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True, slots=True)
class AppSettings:
    openai_api_key: str
    serper_api_key: str
    enable_crewai: bool
    enable_serper: bool
    default_sector: str
    default_output_dir: Path

    @classmethod
    def from_env(cls, project_root: Path) -> "AppSettings":
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", "").strip(),
            serper_api_key=os.getenv("SERPER_API_KEY", "").strip(),
            enable_crewai=_to_bool(os.getenv("STOCK_PICKER_ENABLE_CREWAI"), default=False),
            enable_serper=_to_bool(os.getenv("STOCK_PICKER_ENABLE_SERPER"), default=False),
            default_sector=os.getenv("STOCK_PICKER_DEFAULT_SECTOR", "Technology").strip()
            or "Technology",
            default_output_dir=project_root / os.getenv("STOCK_PICKER_OUTPUT_DIR", "output"),
        )

    def validate(self) -> None:
        if self.enable_crewai and not self.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY is required when STOCK_PICKER_ENABLE_CREWAI is enabled."
            )
        if self.enable_serper and not self.serper_api_key:
            raise ValueError(
                "SERPER_API_KEY is required when STOCK_PICKER_ENABLE_SERPER is enabled."
            )

