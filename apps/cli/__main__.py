import sys
from ansso.core.orchestrator import Orchestrator
from ansso.runtime.logger import setup_logger


def main():
    logger = setup_logger()
    orch = Orchestrator(logger=logger)

    if len(sys.argv) < 2:
        print('Usage: python -m apps.cli "ouvre le dossier cours"')
        raise SystemExit(2)

    command = " ".join(sys.argv[1:])
    result = orch.handle(command)

    # Affichage simple (on enrichira plus tard)
    print(result.message)


if __name__ == "__main__":
    main()
