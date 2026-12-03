from __future__ import annotations

from langchain_core.tools import tool

from app.ports.knowledge import get_knowledge_port
from app.ports.memory import get_memory_port
from app.ports.search import get_search_port


@tool
def search_yby_memory(query: str, limit: int = 5) -> str:
    """Busca memória pessoal de longo prazo (Mem0). Não use para PDFs/manuais."""
    limit = max(1, min(int(limit), 10))
    try:
        hits = get_memory_port().search(query, limit=limit)
    except Exception as exc:  # noqa: BLE001
        return f"Memória pessoal indisponível: {exc}"
    if not hits:
        return "Nenhuma memória pessoal encontrada."
    lines = []
    for hit in hits:
        score = f" score={hit.score:.3f}" if isinstance(hit.score, float) else ""
        lines.append(f"- ({hit.id}){score} {hit.memory}")
    return "Memória pessoal:\n" + "\n".join(lines)


@tool
def search_yby_knowledge(query: str, limit: int = 5) -> str:
    """Busca conhecimento/RAG (Open Notebook ou Qdrant de docs). Não é Mem0."""
    limit = max(1, min(int(limit), 10))
    hits = get_knowledge_port().search(query, limit=limit)
    if not hits:
        return "Nenhum trecho de conhecimento encontrado."
    lines = []
    for hit in hits:
        score = f" score={hit.score:.3f}" if isinstance(hit.score, float) else ""
        lines.append(f"- [{hit.source}]{score} {hit.text[:800]}")
    return "Conhecimento:\n" + "\n".join(lines)


@tool
def web_search(query: str, limit: int = 5) -> str:
    """Busca web privada via SearXNG. Bloqueada em modo privado."""
    limit = max(1, min(int(limit), 10))
    try:
        hits = get_search_port().search(query, limit=limit)
    except Exception as exc:  # noqa: BLE001
        return f"Busca web indisponível: {exc}"
    if not hits:
        return "Sem resultados (modo privado ou SearXNG vazio)."
    lines = [f"- {h.title} — {h.url}\n  {h.snippet}" for h in hits]
    return "Resultados SearXNG:\n" + "\n".join(lines)
