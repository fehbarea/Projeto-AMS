# -*- coding: utf-8 -*-
"""Roda a Demonstração 01 num destino, sem pedir configuração a quem conduz.

    python rodar.py                 # destino local (o container do compose)
    python rodar.py --destino nuvem # destino nuvem (o serviço gerenciado)

Por que este arquivo existe
---------------------------
A demonstração mostra a MESMA gravação em dois destinos, e a diferença entre
eles é só o conteúdo de quatro variáveis de ambiente (D4-E2 slide 26, item 4).
Definir quatro variáveis à mão, na forma do console certo, no meio da aula, é
o passo que trava a demonstração — e não ensina nada que o slide já não diga.

De onde vêm os valores, em ordem:

  1. do ambiente, se já estiverem definidos (quem define, manda);
  2. do arquivo `credenciais-das-demonstracoes.env`, se existir ao lado desta
     pasta — é o arquivo da PASTA DO PROFESSOR, com as contas de teste da
     coordenação, e ele não viaja em pacote nenhum;
  3. dos padrões do próprio arquivo de orquestração, no destino local.

O que este programa nunca faz: imprimir um valor. Ele diz o nome da variável,
de onde ela veio e quantos caracteres tem — que é o que a demonstração precisa
mostrar para provar que as quatro mudaram.

Uma distinção que vale dizer à turma, se a pergunta aparecer: o arquivo de
credenciais existe na pasta de quem conduz a aula, com contas de teste
gratuitas, e é conveniência de demonstração. **No projeto do aluno a regra é
outra, e é a que vale na entrega:** chave vem do ambiente do comando e nunca
de arquivo versionado — é o que o laboratório 01 confere no slide 34.
"""

from __future__ import annotations

import argparse
import os
import runpy
import sys
from pathlib import Path

for canal in (sys.stdout, sys.stderr):
    if hasattr(canal, "reconfigure"):
        canal.reconfigure(encoding="utf-8", errors="replace")

_AQUI = Path(__file__).resolve().parent
_NOME_DO_ARQUIVO = "credenciais-das-demonstracoes.env"

# Os candidatos, validados pela existência do arquivo (nunca pelo diretório
# corrente): ao lado deste programa, na pasta das demonstrações, e um nível
# acima dela — os três arranjos em que a pasta do professor aparece.
_CANDIDATOS = (
    _AQUI / _NOME_DO_ARQUIVO,
    _AQUI.parent / _NOME_DO_ARQUIVO,
    _AQUI.parents[1] / _NOME_DO_ARQUIVO,
    Path.cwd() / _NOME_DO_ARQUIVO,
)

# As quatro do slide 26, mais o bucket. O prefixo diz o destino no arquivo de
# credenciais: NUVEM_OBJETOS_URL, NUVEM_OBJETOS_ACCESS_KEY, e assim por diante.
_VARIAVEIS = ("OBJETOS_URL", "OBJETOS_ACCESS_KEY", "OBJETOS_SECRET_KEY", "OBJETOS_BUCKET")

# O destino local não precisa de credencial de ninguém: são os padrões que o
# compose-com-objetos.yml declara, para um serviço que só existe nesta máquina
# e desaparece no `down -v`.
_PADRAO_LOCAL = {
    "OBJETOS_URL": "http://localhost:9000",
    "OBJETOS_ACCESS_KEY": "demonstracao",
    "OBJETOS_SECRET_KEY": "demonstracao-local",
}


def _achar_credenciais() -> Path | None:
    for candidato in _CANDIDATOS:
        if candidato.is_file():
            return candidato
    return None


def _ler_credenciais(caminho: Path) -> dict[str, str]:
    """Lê o arquivo de credenciais. Aceita `=` dentro do valor (URL tem)."""
    valores: dict[str, str] = {}
    for linha in caminho.read_text(encoding="utf-8", errors="replace").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        nome, valor = linha.split("=", 1)
        valor = valor.strip()
        if valor:
            valores[nome.strip()] = valor
    return valores


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Roda a Demonstração 01 contra o destino escolhido.")
    parser.add_argument("--destino", default="local", choices=["local", "nuvem"])
    args = parser.parse_args()

    arquivo = _achar_credenciais()
    do_arquivo = _ler_credenciais(arquivo) if arquivo else {}
    prefixo = "NUVEM_" if args.destino == "nuvem" else "LOCAL_"

    print(f"Demonstração 01 — destino {args.destino}")
    if arquivo:
        print(f"credenciais: {arquivo}")
    print("-" * 60)

    # A região não é uma das quatro do slide: ela não muda o que a
    # demonstração ensina, e por isso não entra na lista impressa. Mas a
    # assinatura da norma S3 a exige, e o serviço gerenciado recusa a
    # chamada sem ela — o MinIO local não se importa. O cliente do projeto
    # não a recebe por parâmetro de propósito (seriam cinco variáveis no
    # slide, para ganhar nada), então ela entra pelo nome que a própria
    # biblioteca lê.
    regiao = os.environ.get("AWS_DEFAULT_REGION") or do_arquivo.get(prefixo + "OBJETOS_REGIAO")
    if regiao:
        os.environ["AWS_DEFAULT_REGION"] = regiao

    faltando = []
    for nome in _VARIAVEIS:
        if os.environ.get(nome):
            origem = "ambiente"
        elif do_arquivo.get(prefixo + nome):
            os.environ[nome] = do_arquivo[prefixo + nome]
            origem = "arquivo de credenciais"
        elif args.destino == "local" and nome in _PADRAO_LOCAL:
            os.environ[nome] = _PADRAO_LOCAL[nome]
            origem = "padrão do destino local"
        else:
            origem = None

        if origem is None:
            if nome != "OBJETOS_BUCKET":   # o bucket tem padrão no programa
                faltando.append(nome)
            print(f"  {nome:<19} (vazia)")
        else:
            print(f"  {nome:<19} de {origem}, {len(os.environ[nome])} caracteres")

    if faltando:
        print("-" * 60)
        print("não tenho os valores do destino " + args.destino + ":")
        for nome in faltando:
            print(f"  {prefixo}{nome}")
        print()
        if arquivo:
            print(f"o que fazer: preencha as linhas acima em {arquivo}")
        else:
            print("o que fazer: não achei o arquivo de credenciais. Procurei em:")
            for candidato in _CANDIDATOS:
                print(f"  {candidato}")
            print("ele existe na pasta de quem conduz a aula; o aluno define as")
            print("variáveis no ambiente do comando, com a conta dele.")
        print()
        print("e a rota que não depende de nada disso: a gravação")
        print("gravado/destino-nuvem.txt substitui este passo inteiro — o passo")
        print("4 da demonstração continua igual.")
        return 2

    print("-" * 60)
    sys.argv = ["demonstrar.py"]
    runpy.run_path(str(_AQUI / "demonstrar.py"), run_name="__main__")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
