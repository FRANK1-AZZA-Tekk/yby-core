from __future__ import annotations

import subprocess
from pathlib import Path

from langchain_core.tools import tool

from app.tools.files import allowed_root


@tool
def platformio_build(project_path: str) -> str:
    """Compila um projeto PlatformIO dentro da pasta permitida do YBY."""
    root = allowed_root()
    project = (root / project_path).resolve()

    if not project.is_relative_to(root):
        return "Erro: caminho fora da pasta permitida."

    if not (project / "platformio.ini").exists():
        return "Erro: projeto não possui platformio.ini."

    result = subprocess.run(
        ["pio", "run", "--project-dir", str(project)],
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    output = result.stdout[-4000:] + result.stderr[-2000:]
    return f"Build finalizado com código {result.returncode}.\n\n{output}"
