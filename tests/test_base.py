"""Tests for base adapter and registry."""

import pytest

from veritas_adapters.base import BaseAdapter
from veritas_adapters.registry import AdapterRegistry


class MockAdapter(BaseAdapter):
    """Mock adapter for testing."""

    def __init__(self) -> None:
        self.connected = False

    async def connect(self) -> None:
        self.connected = True

    async def disconnect(self) -> None:
        self.connected = False

    async def health_check(self) -> bool:
        return self.connected

    async def store(self, entity_id, data, metadata) -> str:
        return entity_id

    async def retrieve(self, entity_id):
        return {"entity_id": entity_id}

    async def query(self, query_params):
        return []

    async def delete(self, entity_id) -> bool:
        return True


class TestAdapterRegistry:
    """Tests for AdapterRegistry."""

    def test_register_and_get(self) -> None:
        registry = AdapterRegistry()
        adapter = MockAdapter()
        registry.register("mock", adapter)
        assert registry.get("mock") is adapter

    def test_get_missing_raises(self) -> None:
        registry = AdapterRegistry()
        with pytest.raises(KeyError):
            registry.get("nonexistent")

    def test_list_adapters(self) -> None:
        registry = AdapterRegistry()
        registry.register("a", MockAdapter())
        registry.register("b", MockAdapter())
        assert sorted(registry.list_adapters()) == ["a", "b"]

    @pytest.mark.asyncio
    async def test_connect_all(self) -> None:
        registry = AdapterRegistry()
        adapter = MockAdapter()
        registry.register("mock", adapter)
        await registry.connect_all()
        assert adapter.connected

    @pytest.mark.asyncio
    async def test_health_check_all(self) -> None:
        registry = AdapterRegistry()
        adapter = MockAdapter()
        registry.register("mock", adapter)
        await adapter.connect()
        results = await registry.health_check_all()
        assert results["mock"] is True
