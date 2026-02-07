from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from ansso.nlu.intent_parser import Intent
from ansso.runtime.errors import ToolError
from ansso.tools.os.open_path import open_path


@dataclass
class ExecResult:
    ok: bool
    message: str
    data: Optional[dict[str, Any]] = None


class Executor:
    def __init__(self, logger):
        self.logger = logger

    def run(self, intent: Intent) -> ExecResult:
        self.logger.info(f"[executor] run intent={intent}")

        if intent.type == "help":
            return ExecResult(
                ok=True,
                message=(
                    "Commandes:\n"
                    "- ouvre le dossier <nom|chemin>\n"
                    "- ouvre le fichier <nom|chemin>\n"
                    "- ouvre <nom|chemin>\n"
                ),
            )

        if intent.type == "open_path":
            if not intent.target:
                return ExecResult(ok=False, message="Il me manque la cible à ouvrir.")

            try:
                resolved = open_path(intent.target, kind=intent.kind, logger=self.logger)
                return ExecResult(ok=True, message=f"Ouvert: {resolved}", data={"path": resolved})
            except ToolError as e:
                return ExecResult(ok=False, message=str(e), data={"tool": "open_path"})

        return ExecResult(ok=False, message=f"Intent non supporté: {intent.type}")
