"""Abstract base adapter for VERITAS polyglot persistence."""

from abc import ABC, abstractmethod
from typing import Any


class BaseAdapter(ABC):
    """Abstract base class for all VERITAS database adapters.

    All adapters must implement this interface to be compatible with
    the VERITAS routing engine and adapter registry.
    """

    @abstractmethod
    async def connect(self) -> None:
        """Establish connection to the database."""
        ...

    @abstractmethod
    async def disconnect(self) -> None:
        """Close connection to the database."""
        ...

    @abstractmethod
    async def health_check(self) -> bool:
        """Check if the database connection is healthy.

        Returns:
            True if connection is healthy, False otherwise.
        """
        ...

    @abstractmethod
    async def store(
        self,
        entity_id: str,
        data: dict[str, Any],
        metadata: dict[str, Any],
    ) -> str:
        """Store data with provenance metadata.

        Args:
            entity_id: Global UUID for the entity.
            data: The data payload to store.
            metadata: Provenance metadata (trust_score, tier, lineage, etc.).

        Returns:
            The entity_id of the stored record.
        """
        ...

    @abstractmethod
    async def retrieve(self, entity_id: str) -> dict[str, Any] | None:
        """Retrieve data by entity ID.

        Args:
            entity_id: Global UUID for the entity.

        Returns:
            The stored data with metadata, or None if not found.
        """
        ...

    @abstractmethod
    async def query(self, query_params: dict[str, Any]) -> list[dict[str, Any]]:
        """Execute a query against the database.

        Args:
            query_params: Database-specific query parameters.

        Returns:
            List of matching records.
        """
        ...

    @abstractmethod
    async def delete(self, entity_id: str) -> bool:
        """Delete data by entity ID.

        Args:
            entity_id: Global UUID for the entity.

        Returns:
            True if deletion was successful, False otherwise.
        """
        ...
