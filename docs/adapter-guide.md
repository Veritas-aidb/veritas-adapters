# Adapter Development Guide

## Overview

This guide explains how to implement a new database adapter for the VERITAS polyglot persistence layer. All adapters must implement the `BaseAdapter` abstract class to ensure compatibility with the routing engine and adapter registry.

## BaseAdapter Interface

```python
from abc import ABC, abstractmethod
from typing import Any

class BaseAdapter(ABC):
    async def connect(self) -> None: ...
    async def disconnect(self) -> None: ...
    async def health_check(self) -> bool: ...
    async def store(self, entity_id: str, data: dict, metadata: dict) -> str: ...
    async def retrieve(self, entity_id: str) -> dict | None: ...
    async def query(self, query_params: dict) -> list[dict]: ...
    async def delete(self, entity_id: str) -> bool: ...
```

### Method Details

| Method | Purpose | Returns |
|--------|---------|---------|
| `connect()` | Establish connection/pool to the database | None |
| `disconnect()` | Close connection/pool cleanly | None |
| `health_check()` | Verify connection is alive and responsive | `bool` |
| `store()` | Persist data with provenance metadata | `entity_id` |
| `retrieve()` | Fetch data by global UUID | `dict` or `None` |
| `query()` | Execute database-specific queries | `list[dict]` |
| `delete()` | Remove data by global UUID | `bool` |

## Implementing a New Adapter

### Step 1: Create Adapter Directory

```
src/veritas_adapters/your_db/
├── __init__.py      # Exports YourDbAdapter
├── adapter.py       # Main adapter implementation
└── config.py        # Connection configuration (optional)
```

### Step 2: Implement the Adapter

```python
from veritas_adapters.base import BaseAdapter

class YourDbAdapter(BaseAdapter):
    def __init__(self, host: str, port: int, **kwargs):
        self._host = host
        self._port = port
        self._client = None

    async def connect(self) -> None:
        # Initialize connection pool or client
        self._client = await create_client(self._host, self._port)

    async def disconnect(self) -> None:
        if self._client:
            await self._client.close()
            self._client = None

    async def health_check(self) -> bool:
        try:
            await self._client.ping()
            return True
        except Exception:
            return False

    async def store(self, entity_id, data, metadata) -> str:
        # Store data with entity_id as the key
        # Include metadata (trust_score, tier, lineage) alongside data
        await self._client.put(entity_id, {**data, "_metadata": metadata})
        return entity_id

    async def retrieve(self, entity_id):
        result = await self._client.get(entity_id)
        return result if result else None

    async def query(self, query_params):
        return await self._client.search(**query_params)

    async def delete(self, entity_id) -> bool:
        return await self._client.remove(entity_id)
```

### Step 3: Add Dependencies

Add optional dependencies to `pyproject.toml`:

```toml
[project.optional-dependencies]
your_db = ["your-db-client>=1.0.0"]
```

### Step 4: Write Tests

```python
import pytest
from veritas_adapters.your_db import YourDbAdapter

class TestYourDbAdapter:
    @pytest.mark.asyncio
    async def test_connect_disconnect(self):
        adapter = YourDbAdapter(host="localhost", port=1234)
        await adapter.connect()
        assert await adapter.health_check()
        await adapter.disconnect()

    @pytest.mark.asyncio
    async def test_store_retrieve(self):
        adapter = YourDbAdapter(host="localhost", port=1234)
        await adapter.connect()
        await adapter.store("test-id", {"key": "value"}, {"trust_score": 0.9})
        result = await adapter.retrieve("test-id")
        assert result is not None
        await adapter.disconnect()
```

### Step 5: Register in the Adapter Registry

```python
from veritas_adapters import AdapterRegistry
from veritas_adapters.your_db import YourDbAdapter

registry = AdapterRegistry()
registry.register("your_db", YourDbAdapter(host="localhost", port=1234))
```

## Metadata Contract

All adapters must handle the following metadata fields when storing data:

| Field | Type | Description |
|-------|------|-------------|
| `trust_score` | float (0.0-1.0) | Quality trust score |
| `uncertainty` | float (0.0-1.0) | Confidence bound on trust score |
| `tier` | string | Medallion tier (bronze/silver/gold/platinum) |
| `source_id` | string | Origin data source identifier |
| `timestamp` | ISO 8601 | When the data was ingested |
| `lineage` | list[string] | Chain of transformations applied |

## Error Handling

- Raise `ConnectionError` for connection failures
- Raise `TimeoutError` for operation timeouts
- Return `None` or `False` for not-found cases (do not raise)
- Log all errors with structured context (adapter name, operation, entity_id)

## Testing Strategy

- **Unit tests**: Mock the database client, test adapter logic
- **Integration tests**: Use Docker Compose to spin up real databases
- **Health check tests**: Verify the adapter correctly reports connection status
