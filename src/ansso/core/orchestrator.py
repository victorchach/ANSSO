from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Any

from ansso.nlu.intent_parser import parse_intent, Intent
from ansso.runtime.executor import Executor
from ansso.runtime.errors import AnssoError


@dataclass
class OrchestratorResult:
    ok: bool
    message: str
    data: Optional[dict[str, Any]] = None


class Orchestrator:
    def __init__(self, logger):
        self.logger = logger
        self.executor = Executor(logger=logger)

    def handle(self, user_text: str) -> OrchestratorResult:
        self.logger.info(f"[orchestrator] input={user_text!r}")

        try:
            intent: Intent = parse_intent(user_text)
            self.logger.info(f"[orchestrator] intent={intent}")

            exec_result = self.executor.run(intent)
            self.logger.info(f"[orchestrator] done ok={exec_result.ok}")

            return OrchestratorResult(ok=exec_result.ok, message=exec_result.message, data=exec_result.data)

        except MiaError as e:
            self.logger.error(f"[orchestrator] MiaError: {e}")
            return OrchestratorResult(ok=False, message=str(e), data={"type": e.__class__.__name__})

        except Exception as e:
            self.logger.exception("[orchestrator] Unexpected error")
            return OrchestratorResult(ok=False, message=f"Erreur inattendue: {e}", data={"type": "Unexpected"})
