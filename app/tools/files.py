from __future__ import annotations

from pathlib import Path

from langchain_core.tools import tool

from app.settings import get_settings


def allowed_root() -> Path:
    settings = get_settings()
    if settings.yby_allowed_root:
        root = Path(settings.yby_allowed_root).expanduser().resolve()
    else:
        root = (Path.home() / "yby").resolve()
    return root


def safe_path(relative_path: str, *, project_root: str | None = None) -> Path:
    root = allowed_root()
    path = (root / relative_path).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Acesso fora da pasta permitida do YBY.")
    if project_root:
        scoped = (root / project_root).resolve()
        if not scoped.is_relative_to(root):
            raise ValueError("project_root inválido.")
        if not path.is_relative_to(scoped):
            raise ValueError("Acesso fora do project_root da sessão.")
    return path


@tool
def read_yby_file(relative_path: str) -> str:
    """Lê um arquivo dentro da pasta permitida do projeto YBY."""
    path = safe_path(relative_path)
    if not path.exists():
        return f"Arquivo não encontrado: {relative_path}"
    if not path.is_file():
        return f"Caminho não é arquivo: {relative_path}"
    return path.read_text(encoding="utf-8")[:8000]


@tool
def write_yby_file(relative_path: str, content: str) -> str:
    """Escreve um arquivo dentro da pasta permitida do projeto YBY."""
    if len(content) > 500_000:
        return "Erro: conteúdo excede o limite de 500KB."
    path = safe_path(relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"Arquivo salvo: {relative_path}"
