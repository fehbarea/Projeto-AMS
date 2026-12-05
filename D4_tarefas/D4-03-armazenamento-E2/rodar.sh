#!/bin/sh
# rodar.sh -- Demonstracao 01 no destino escolhido (padrao: local).
#   ./rodar.sh            destino local, sem configurar nada
#   ./rodar.sh nuvem      destino gerenciado, pelas credenciais da pasta
# Suba o servico local antes:
#   docker compose -f compose-com-objetos.yml up -d objetos
cd "$(dirname "$0")" || exit 1
python rodar.py --destino "${1:-local}"
