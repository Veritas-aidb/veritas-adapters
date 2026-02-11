"""VERITAS Adapters: Database connectors for polyglot persistence."""

from veritas_adapters.base import BaseAdapter
from veritas_adapters.registry import AdapterRegistry

__version__ = "0.1.0"
__all__ = ["BaseAdapter", "AdapterRegistry"]
