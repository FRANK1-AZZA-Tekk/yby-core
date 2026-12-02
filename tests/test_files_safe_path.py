from pathlib import Path

import pytest

from app.tools import files as files_mod


def test_safe_path_blocks_traversal(tmp_path, monkeypatch):
    root = tmp_path / "yby"
    root.mkdir()
    monkeypatch.setenv("YBY_ALLOWED_ROOT", str(root))
    files_mod.get_settings.cache_clear()
    from app.settings import get_settings

    get_settings.cache_clear()

    # re-import allowed_root with new settings
    monkeypatch.setattr(files_mod, "allowed_root", lambda: root.resolve())

    with pytest.raises(ValueError):
        files_mod.safe_path("../etc/passwd")

    target = files_mod.safe_path("projects/a.txt")
    assert target.is_relative_to(root.resolve())


def test_write_size_limit(tmp_path, monkeypatch):
    root = tmp_path / "yby"
    root.mkdir()
    monkeypatch.setattr(files_mod, "allowed_root", lambda: root.resolve())
    monkeypatch.setattr(files_mod, "safe_path", lambda relative_path, **kw: (root / relative_path).resolve())

    result = files_mod.write_yby_file.invoke(
        {"relative_path": "big.txt", "content": "x" * 500_001}
    )
    assert "Erro" in result
