# -*- coding: utf-8 -*-
"""O roteador de ferramentas — chega LIGADO e VAZIO, de propósito.

Este arquivo NÃO é exercício: é um contrato com a disciplina seguinte (D5).
Ela acrescenta aqui `POST /tools/<nome>` para cada ferramenta do agente — o
modelo preditivo dela é a primeira. O roteador já está incluído na aplicação
(`app.include_router(roteador)` em principal.py), então a D5 só acrescenta
rotas: nada de ligar roteador novo nem mexer na aplicação.

Se você chegou até aqui querendo apagar este arquivo: ele é o ponto de
extensão prometido; apagá-lo quebra o contrato e a disciplina seguinte
reencontra o buraco no meio da aula dela.
"""

from fastapi import APIRouter

roteador = APIRouter(prefix="/tools", tags=["ferramentas"])

# Nenhuma rota por enquanto — é o estado correto deste arquivo hoje.
# A D5 acrescenta a primeira:  @roteador.post("/<nome>")
