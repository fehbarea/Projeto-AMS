"""Verifica os três requisitos de infraestrutura da AO1: banco, pgvector e objetos."""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

for canal in (sys.stdout, sys.stderr):
    if hasattr(canal, "reconfigure"):
        canal.reconfigure(encoding="utf-8", errors="replace")

try:
    import psycopg
    from botocore.exceptions import BotoCoreError, ClientError
    from dotenv import load_dotenv

    from ams import objetos
except ModuleNotFoundError as erro:
    print("❌ O verificador não conseguiu iniciar.")
    print(f"   Dependência ausente: {erro.name}")
    print("   O que fazer: instale as dependências com `pip install -r requirements.txt`.")
    raise SystemExit(2) from None


@dataclass(frozen=True)
class Item:
    nome: str
    ok: bool | None
    detalhe: str
    remedio: str = ""


def verificar_banco(url: str) -> Item:
    if not url:
        return Item(
            "banco responde",
            False,
            "BANCO_URL não está configurada.",
            "Preencha BANCO_URL no .env. Dentro do Compose use o endereço "
            "`banco:5432`; no terminal do host use `localhost` e a porta publicada.",
        )

    try:
        with psycopg.connect(url, connect_timeout=5) as conexao:
            conexao.execute("SELECT 1").fetchone()
    except psycopg.Error as erro:
        return Item(
            "banco responde",
            False,
            f"Não foi possível conectar ({type(erro).__name__}).",
            "Confira BANCO_URL e se o serviço banco está saudável. No Compose, "
            "rode `docker compose -f infra/docker-compose.yml --env-file .env up -d banco`.",
        )

    return Item("banco responde", True, "Consulta SELECT 1 respondeu.")


def verificar_extensao_vector(url: str, banco_ok: bool) -> Item:
    if not banco_ok:
        return Item(
            "extensão vector instalada",
            None,
            "Não verificada porque o banco não respondeu.",
            "Corrija a conexão do banco e rode o verificador novamente.",
        )

    try:
        with psycopg.connect(url, connect_timeout=5) as conexao:
            presente = conexao.execute(
                "SELECT EXISTS ("
                "SELECT 1 FROM pg_extension WHERE extname = 'vector'"
                ")"
            ).fetchone()[0]
    except psycopg.Error as erro:
        return Item(
            "extensão vector instalada",
            False,
            f"Não foi possível consultar a extensão ({type(erro).__name__}).",
            "Confira se BANCO_URL aponta para o banco correto e tente novamente.",
        )

    if not presente:
        return Item(
            "extensão vector instalada",
            False,
            "A extensão vector ainda não foi ativada neste banco.",
            "Execute `CREATE EXTENSION IF NOT EXISTS vector;` no banco "
            "(por exemplo, com `vetores/ams-criar-tabela.sql`).",
        )

    return Item("extensão vector instalada", True, "A extensão está ativa.")


def verificar_armazenamento_objetos() -> Item:
    obrigatorias = ("OBJETOS_URL", "OBJETOS_ACCESS_KEY", "OBJETOS_SECRET_KEY")
    faltando = [nome for nome in obrigatorias if not os.environ.get(nome, "").strip()]
    if faltando:
        return Item(
            "armazenamento de objetos responde",
            False,
            f"Variáveis não configuradas: {', '.join(faltando)}.",
            "Passe as variáveis do MinIO para o serviço api no Compose; dentro da "
            "rede, OBJETOS_URL deve ser `http://objetos:9000`.",
        )

    try:
        resposta = objetos.cliente().list_buckets()
    except ClientError as erro:
        codigo = erro.response.get("Error", {}).get("Code", "erro S3")
        return Item(
            "armazenamento de objetos responde",
            False,
            f"O serviço S3 recusou a solicitação ({codigo}).",
            "Confira as credenciais OBJETOS_ACCESS_KEY e OBJETOS_SECRET_KEY "
            "e se o serviço objetos está saudável.",
        )
    except (BotoCoreError, ValueError) as erro:
        return Item(
            "armazenamento de objetos responde",
            False,
            f"Não foi possível acessar o serviço S3 ({type(erro).__name__}).",
            "Confira OBJETOS_URL e se o serviço objetos está saudável. Dentro do "
            "Compose, use `http://objetos:9000`.",
        )

    quantidade = len(resposta.get("Buckets", []))
    return Item(
        "armazenamento de objetos responde",
        True,
        f"A API S3 respondeu; {quantidade} bucket(s) visível(is).",
    )


def imprimir_item(indice: int, item: Item) -> None:
    if item.ok is True:
        marca, estado = "✅", "OK"
    elif item.ok is False:
        marca, estado = "❌", "FALHOU"
    else:
        marca, estado = "⚠️", "NÃO VERIFICADO"

    print(f"[{indice}/3] {item.nome}: {estado} {marca} — {item.detalhe}")
    if item.remedio:
        print(f"       O que fazer: {item.remedio}")


def main() -> int:
    load_dotenv(RAIZ / ".env")
    url = os.environ.get("BANCO_URL", "").strip()

    banco = verificar_banco(url)
    itens = (
        banco,
        verificar_extensao_vector(url, banco.ok is True),
        verificar_armazenamento_objetos(),
    )

    print("Verificação do stack AMS")
    for indice, item in enumerate(itens, start=1):
        imprimir_item(indice, item)

    falhou = any(item.ok is False for item in itens)
    if falhou:
        print("❌ Corrija os itens indicados e rode novamente.")
    else:
        print("✅ Os três itens foram verificados.")
    return 1 if falhou else 0


if __name__ == "__main__":
    raise SystemExit(main())
