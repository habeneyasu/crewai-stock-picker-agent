"""Crew composition placeholder."""


class CrewAssembly:
    """Assemble agent and task configuration into a runnable crew."""

    def build(self):
        """Build crew runtime object."""
        raise NotImplementedError("Implement CrewAI assembly in CrewAssembly.build().")

