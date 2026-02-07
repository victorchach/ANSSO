from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Literal, Optional

from ansso.runtime.errors import IntentNotUnderstood


IntentType = Literal["open_path", "help"]


@dataclass(frozen=True)
class Intent:
    type: IntentType
    # pour open_path
    target: Optional[str] = None
    kind: Optional[Literal["folder", "file", "unknown"]] = "unknown"


# Regex simples (v0)
RE_OPEN_FOLDER = re.compile(r"^\s*(ouvre|open)\s+(le\s+)?(dossier|folder)\s+(?P<target>.+?)\s*$", re.IGNORECASE)
RE_OPEN_FILE = re.compile(r"^\s*(ouvre|open)\s+(le\s+)?(fichier|file)\s+(?P<target>.+?)\s*$", re.IGNORECASE)
RE_OPEN_GENERIC = re.compile(r"^\s*(ouvre|open)\s+(?P<target>.+?)\s*$", re.IGNORECASE)
RE_HELP = re.compile(r"^\s*(help|\?|aide)\s*$", re.IGNORECASE)


def parse_intent(text: str) -> Intent:
    t = text.strip()

    if RE_HELP.match(t):
        return Intent(type="help")

    m = RE_OPEN_FOLDER.match(t)
    if m:
        return Intent(type="open_path", target=m.group("target"), kind="folder")

    m = RE_OPEN_FILE.match(t)
    if m:
        return Intent(type="open_path", target=m.group("target"), kind="file")

    m = RE_OPEN_GENERIC.match(t)
    if m:
        # “ouvre cours” => on laisse kind=unknown, le tool décidera
        return Intent(type="open_path", target=m.group("target"), kind="unknown")

    raise IntentNotUnderstood(
        "Je n’ai pas compris. Exemples: "
        '"ouvre le dossier cours", "ouvre le fichier notes.txt", "open folder Downloads".'
    )
