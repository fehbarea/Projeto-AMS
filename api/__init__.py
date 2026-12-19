# -*- coding: utf-8 -*-
"""A camada de API do seu projeto (D4-E3 slides 5–7).

Este arquivo existe para que a pasta `api/` seja um PACOTE Python — é o que
faz `from .adaptador_baseline import decidir`, no `principal.py`, encontrar o
vizinho; e é o que faz `uvicorn api.principal:app` achar o módulo. Sem ele, a
imagem constrói sem reclamar e a subida morre com
`ModuleNotFoundError: No module named 'api'`.

Pode ficar com este conteúdo ou vazio — o que não pode é faltar.

A rota não é onde o agente pensa; é onde ele atende: recebe, valida, chama a
função que decide e traduz o resultado.
"""
