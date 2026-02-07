from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Literal, Optional

from ansso.runtime.errors import PathNotFound, ToolError

Kind = Literal["folder", "file", "unknown"]


def _candidate_paths(target: str) -> list[Path]:
    """
    v0: résout une cible de plusieurs façons simples.
    - chemin absolu / relatif
    - ~
    - dans le dossier HOME (ex: "cours" => ~/cours)
    - dans ~/Documents (ex: "cours" => ~/Documents/cours)
    """
    t = target.strip().strip('"').strip("'")
    p = Path(os.path.expanduser(t))

    candidates: list[Path] = []

    # tel quel
    candidates.append(p)

    # relatif à cwd
    candidates.append(Path.cwd() / p)

    # dans HOME
    candidates.append(Path.home() / p)

    # dans Documents
    candidates.append(Path.home() / "Documents" / p)

    return candidates


def open_path(target: str, kind: Kind = "unknown", logger=None) -> str:
    candidates = _candidate_paths(target)

    existing: Optional[Path] = None
    for c in candidates:
        if c.exists():
            existing = c
            break

    if existing is None:
        msg = "Cible introuvable. J'ai testé:\n" + "\n".join(f"- {c}" for c in candidates)
        raise PathNotFound(msg)

    # Si l'utilisateur a demandé "folder" mais que c'est un fichier, ou inversement, on reste tolérant en v0
    # (on durcira plus tard).
    try:
        if logger:
            logger.info(f"[tool:open_path] opening {existing}")

        # macOS: open <path>
        subprocess.run(["open", str(existing)], check=False)

        return str(existing.resolve())

    except Exception as e:
        raise ToolError(f"Impossible d'ouvrir {existing}: {e}")
