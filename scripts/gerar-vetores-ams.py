"""Gera vetores para vetores/ams-trechos.csv usando a chave do .env da raiz.

Uso:
    python scripts/gerar-vetores-ams.py
    python scripts/gerar-vetores-ams.py --rota local
"""

from __future__ import annotations

import argparse
import runpy
import sys
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
GERADOR = RAIZ / "D4_tarefas" / "D4-02-laboratorios-E2" / "gerar-vetores.py"
TRECHOS = RAIZ / "vetores" / "ams-trechos.csv"
SAIDA = RAIZ / "vetores" / "ams-vetores.csv"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rota", choices=("api", "local"), default="api")
    argumentos = parser.parse_args()

    load_dotenv(RAIZ / ".env")
    sys.argv = [
        str(GERADOR),
        "--rota",
        argumentos.rota,
        "--trechos",
        str(TRECHOS),
        "--saida",
        str(SAIDA),
    ]
    runpy.run_path(str(GERADOR), run_name="__main__")


if __name__ == "__main__":
    main()
