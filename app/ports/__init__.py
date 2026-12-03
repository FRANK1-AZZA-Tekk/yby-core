"""Ports HTTP — contratos com a stack Docker (sem SDKs no grafo)."""

from app.ports.knowledge import KnowledgePort, get_knowledge_port
from app.ports.memory import MemoryPort, get_memory_port
from app.ports.search import SearchPort, get_search_port

__all__ = [
    "KnowledgePort",
    "MemoryPort",
    "SearchPort",
    "get_knowledge_port",
    "get_memory_port",
    "get_search_port",
]
