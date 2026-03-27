"""Push notification provider placeholder."""


class PushNotificationProvider:
    """Provider abstraction for outbound decision notifications."""

    def send(self, message: str) -> None:
        """Send notification message."""
        raise NotImplementedError("Implement push provider integration.")

