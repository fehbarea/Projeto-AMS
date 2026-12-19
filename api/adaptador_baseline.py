# -*- coding: utf-8 -*-
"""O adaptador da linha de base — a única função que é SUA nesta API.

A rota `/decidir` chama SEMPRE o adaptador, nunca o seu código diretamente
(D4-E3 slide 6). É esta assinatura que faz quarenta e quatro linhas de base
diferentes caberem no mesmo formato — **a assinatura não muda**; quem muda é
o corpo.

Quem não trouxe a linha de base da disciplina anterior usa a regra trivial
sugerida no comentário e migra a sua depois.
"""

from __future__ import annotations

import sys

# Emojis e acentos precisam sobreviver ao console do Windows mesmo quando a
# saída é redirecionada para arquivo (o PowerShell às vezes usa cp1252 aí).
for canal in (sys.stdout, sys.stderr):
    if hasattr(canal, "reconfigure"):
        canal.reconfigure(encoding="utf-8", errors="replace")


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Recebe o caso do domínio, devolve a decisão.

    O contrato de retorno é rígido:

      · devolva um dicionário com, no mínimo, as chaves
            `decisao` — o que o sistema diz a fazer
            `fonte`   — quem decidiu (a auditoria da D12 vai pedir)

    A regra por prioridade é o fallback sugerido pelo laboratório. A linha de
    base de `src/ams/baseline.py` exige um registro estruturado da máquina e
    `EstadoDaFrota`, dados que este contrato (`texto`, `prioridade`) não fornece.
    """
    if prioridade <= 2:
        decisao = "atender agora"
    elif prioridade == 3:
        decisao = "agendar na janela da semana"
    else:
        decisao = "aguardar próxima janela"

    return {"decisao": decisao, "fonte": "linha de base"}
