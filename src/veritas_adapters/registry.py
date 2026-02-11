"""Adapter registry for managing polyglot database connections."""

from veritas_adapters.base import BaseAdapter


class AdapterRegistry:
    """Registry for managing multiple database adapters.

    Provides a central point for registering, retrieving, and managing
    adapters across the polyglot persistence layer.
    """

    def __init__(self) -> None:
        self._adapters: dict[str, BaseAdapter] = {}

    def register(self, name: str, adapter: BaseAdapter) -> None:
        """Register a database adapter.

        Args:
            name: Unique name for the adapter (e.g., 'postgres', 'neo4j').
            adapter: An instance of a BaseAdapter implementation.
        """
        self._adapters[name] = adapter

    def get(self, name: str) -> BaseAdapter:
        """Retrieve a registered adapter by name.

        Args:
            name: The registered name of the adapter.

        Returns:
            The registered adapter instance.

        Raises:
            KeyError: If no adapter is registered with the given name.
        """
        if name not in self._adapters:
            registered = ", ".join(self._adapters.keys()) or "none"
            raise KeyError(
                f"No adapter registered with name '{name}'. "
                f"Registered adapters: {registered}"
            )
        return self._adapters[name]

    def list_adapters(self) -> list[str]:
        """List all registered adapter names.

        Returns:
            List of registered adapter names.
        """
        return list(self._adapters.keys())

    async def connect_all(self) -> None:
        """Connect all registered adapters."""
        for adapter in self._adapters.values():
            await adapter.connect()

    async def disconnect_all(self) -> None:
        """Disconnect all registered adapters."""
        for adapter in self._adapters.values():
            await adapter.disconnect()

    async def health_check_all(self) -> dict[str, bool]:
        """Run health checks on all registered adapters.

        Returns:
            Dict mapping adapter name to health status.
        """
        results: dict[str, bool] = {}
        for name, adapter in self._adapters.items():
            try:
                results[name] = await adapter.health_check()
            except Exception:
                results[name] = False
        return results
