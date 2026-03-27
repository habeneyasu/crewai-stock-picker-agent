"""Push notification provider placeholder."""

from pathlib import Path


class PushNotificationProvider:
    """Provider abstraction for outbound decision notifications."""

    def __init__(self, output_dir: Path) -> None:
        self._log_file = output_dir / "notification.log"

    def send(self, message: str) -> None:
        """Persist notification message as a first-step local adapter."""
        self._log_file.parent.mkdir(parents=True, exist_ok=True)
        with self._log_file.open("a", encoding="utf-8") as f:
            f.write(f"{message}\n")

