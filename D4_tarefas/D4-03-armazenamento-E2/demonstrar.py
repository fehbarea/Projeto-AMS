# -*- coding: utf-8 -*-
"""O programa do D4-E2 slide 25, conduzido pelas funções de `exemplo.objetos`.

O slide mostra o código cru de boto3 para que a turma VEJA as quatro variáveis
de ambiente ali dentro; o projeto de referência já embrulha essas linhas em
`src/exemplo/objetos.py`, e a demonstração o usa — não existe um segundo
cliente de objetos neste pacote. O resultado é o mesmo do slide: sobe um
arquivo e lista a contagem, e a saída é equivalente contra o serviço local
em container e contra o serviço gerenciado em nuvem.

As quatro variáveis (slide 26, item 4 — "a diferença"):

    OBJETOS_URL          o endereço do serviço (local ou nuvem)
    OBJETOS_ACCESS_KEY   a chave de acesso
    OBJETOS_SECRET_KEY   a chave secreta
    OBJETOS_BUCKET       o nome do bucket (padrão: projeto)

O arquivo de exemplo vai para `brutos/` (slide 27: o que foi coletado, nunca
alterado) com nome começando por `demo-01-`.
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

for canal in (sys.stdout, sys.stderr):
    if hasattr(canal, "reconfigure"):
        canal.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Onde está o pacote `exemplo`
#
# Este arquivo roda em DOIS arranjos, e nenhum deles pode depender de o
# professor estar na pasta certa:
#
#   1. dentro do pacote D4-03, onde `src/exemplo/` viaja ao lado deste
#      arquivo (foi a ausência disso que travou a demonstração em 10/2026);
#   2. na árvore de fontes da disciplina, onde o pacote mora no projeto de
#      referência, dois níveis acima.
#
# A regra do projeto para este caso: resolvedor de candidatos ancorado em
# `Path(__file__)` e validado pela EXISTÊNCIA DO ARQUIVO, nunca pelo
# diretório corrente. Se nenhum candidato servir, o programa diz quais
# procurou — um `ModuleNotFoundError` cru não ensina nada a quem está com a
# turma esperando.
# ---------------------------------------------------------------------------
_AQUI = Path(__file__).resolve().parent

_CANDIDATOS = (
    _AQUI / "src",                                        # 1. pacote D4-03
    _AQUI.parents[1] / "projeto-referencia" / "src",      # 2. árvore de fontes
    _AQUI / "projeto-referencia" / "src",                 # 3. D4-04 descompactado aqui
)


def _achar_pacote_exemplo() -> Path:
    for candidato in _CANDIDATOS:
        if (candidato / "exemplo" / "objetos.py").is_file():
            return candidato
    print("não achei o pacote `exemplo` (o arquivo exemplo/objetos.py).")
    print("procurei em:")
    for candidato in _CANDIDATOS:
        print(f"  {candidato}")
    raise SystemExit(
        "o que fazer: rode este arquivo da pasta onde ele veio — o pacote "
        "D4-03 traz `src/exemplo/` ao lado dele."
    )


sys.path.insert(0, str(_achar_pacote_exemplo()))

from exemplo import objetos  # noqa: E402


# As quatro variáveis, e como cada uma aparece na saída. Duas são
# credenciais: a demonstração precisa provar que elas MUDARAM, e para isso
# basta o tamanho — valor de chave não entra em gravação que vira pacote.
_VARIAVEIS = (
    ("OBJETOS_URL", False),
    ("OBJETOS_ACCESS_KEY", True),
    ("OBJETOS_SECRET_KEY", True),
    ("OBJETOS_BUCKET", False),
)


def _mostrar_as_quatro() -> None:
    """Imprime as QUATRO variáveis — o item 4 do slide 26 é a saída inteira.

    Imprimir só o endereço deixaria a gravação dizendo que UMA coisa mudou,
    enquanto o slide fecha a demonstração afirmando que foram quatro. Quem
    depende da gravação porque a rede caiu precisa ver as quatro.
    """
    for nome, segredo in _VARIAVEIS:
        valor = os.environ.get(nome, "")
        if not valor:
            padrao = " (o padrão vale: projeto)" if nome == "OBJETOS_BUCKET" else ""
            print(f"{nome:<19}= (vazia){padrao}")
        elif segredo:
            print(f"{nome:<19}= <omitido> — definida, {len(valor)} caracteres")
        else:
            print(f"{nome:<19}= {valor}")


def main() -> None:
    _mostrar_as_quatro()
    print("-" * 60)

    # O bucket sendo criado, com os cinco prefixos do slide 27 (idempotente:
    # rodar de novo não duplica nada).
    criados = objetos.garantir_estrutura()
    print(f"bucket pronto; prefixos criados agora: {', '.join(criados) or 'nenhum (já existia)'}")

    # A primeira gravação (slide 26, item 2).
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as arquivo:
        arquivo.write(
            "Ordem de serviço 001 — oficina exemplo.\n"
            "Serviço: troca de óleo. Total: R$ 450,00.\n"
            "Gravada pela Demonstração 01 (D4-E2 slide 25).\n"
        )
        caminho = Path(arquivo.name)
    chave = objetos.enviar(caminho, "brutos/demo-01-ordem-001.txt")
    caminho.unlink()

    # A listagem que o slide imprime (slide 25, última linha).
    resposta_contagem = len(objetos.listar("brutos/"))
    print(f"objetos: {resposta_contagem}")
    print(f"gravado em: {chave}")
    for item in objetos.listar("brutos/"):
        print("  brutos/", item)


if __name__ == "__main__":
    main()
