# VERITAS Adapters: Database Connectors for Polyglot Persistence

> Pluggable database adapters for the VERITAS polyglot DataOps ecosystem.

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)

## Overview

This repository provides database connector adapters for the [VERITAS architecture](https://github.com/Veritas-aidb/veritas-spec). Each adapter implements a common interface, enabling the VERITAS routing engine to persist data across heterogeneous stores transparently.

## Supported Databases

| Adapter | Database | Status | Description |
|---------|----------|--------|-------------|
| `postgres` | PostgreSQL/TimescaleDB | In Progress | Relational metadata + time-series |
| `neo4j` | Neo4j | In Progress | Knowledge graph |
| `qdrant` | Qdrant | In Progress | Vector embeddings |
| `opensearch` | OpenSearch | In Progress | Full-text search |
| `redis` | Redis | In Progress | In-memory cache / working memory |
| `kafka` | Apache Kafka | In Progress | Event bus connector |
| `blockchain` | Hyperledger Fabric | Planned | Blockchain trust anchoring |

## Installation

```bash
pip install veritas-adapters
```

Or install from source:

```bash
git clone https://github.com/Veritas-aidb/veritas-adapters.git
cd veritas-adapters
pip install -e ".[dev]"
```

## Quick Start

```python
from veritas_adapters import AdapterRegistry
from veritas_adapters.postgres import PostgresAdapter

# Register adapters
registry = AdapterRegistry()
registry.register("postgres", PostgresAdapter(
    host="localhost",
    port=5432,
    database="veritas"
))

# Store data with provenance
adapter = registry.get("postgres")
await adapter.store(
    entity_id="uuid-1234",
    data={"turbine_id": "T001", "active_power_kw": 2450.3},
    metadata={"trust_score": 0.92, "tier": "silver"}
)
```

## Adapter Interface

All adapters implement the `BaseAdapter` abstract class:

```python
class BaseAdapter(ABC):
    async def connect(self) -> None: ...
    async def disconnect(self) -> None: ...
    async def health_check(self) -> bool: ...
    async def store(self, entity_id: str, data: dict, metadata: dict) -> str: ...
    async def retrieve(self, entity_id: str) -> dict: ...
    async def query(self, query_params: dict) -> list: ...
    async def delete(self, entity_id: str) -> bool: ...
```

## Repository Structure

```
veritas-adapters/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── pyproject.toml
├── src/
│   └── veritas_adapters/
│       ├── __init__.py
│       ├── base.py              # Abstract base adapter
│       ├── registry.py          # Adapter registry
│       ├── postgres/
│       │   └── __init__.py
│       ├── neo4j/
│       │   └── __init__.py
│       ├── qdrant/
│       │   └── __init__.py
│       ├── opensearch/
│       │   └── __init__.py
│       ├── redis/
│       │   └── __init__.py
│       └── kafka/
│           └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_base.py
└── docs/
    └── adapter-guide.md
```

## Contributing

We actively welcome contributions. Good first issues:

- Add unit tests for existing adapters
- Improve connection configuration documentation
- Add health check implementations
- Implement adapter for additional databases

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Apache 2.0 — See [LICENSE](LICENSE)

## Related Repositories

- [veritas-spec](https://github.com/Veritas-aidb/veritas-spec) — Architecture specifications
- [veritas-ontology](https://github.com/Veritas-aidb/veritas-ontology) — Domain ontology
