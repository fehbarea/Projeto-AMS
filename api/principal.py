# -*- coding: utf-8 -*-
"""A aplicação FastAPI do seu projeto — a rota que atende e a rota que diagnostica.

Três peças (D4-E3 slides 5 a 7):
  POST /decidir  recebe o caso do domínio e devolve a decisão do adaptador;
  GET  /health   verifica as dependências e diz qual falhou;
  GET  /docs     documentação que nasce sozinha, a partir dos modelos.

Regra da rota: ela não é onde o agente pensa — recebe, valida, chama o
adaptador e traduz (slide 5). Nada de lógica aqui dentro.
"""

from __future__ import annotations

import os

import httpx
import psycopg
from fastapi import FastAPI
from pydantic import BaseModel

from ams import objetos

from .adaptador_baseline import decidir
from .ferramentas import roteador  # o roteador de ferramentas: pronto, ligado e vazio

app = FastAPI(title="API do projeto")
app.include_router(roteador)


# ── os dois modelos — é deles que a documentação nasce sozinha ───────────────

class Caso(BaseModel):
    texto: str
    prioridade: int = 3


class Decisao(BaseModel):
    decisao: str
    fonte: str


# ── a conexão com o banco ────────────────────────────────────────────────────

_conexao = None


def conexao():
    """A conexão com o banco, preguiçosa: cria na primeira necessidade.

    A conexão é refeita quando está fechada; connect_timeout limita a espera
    da rota de saúde quando o banco está indisponível.
    """
    global _conexao
    if _conexao is None or _conexao.closed:
        _conexao = psycopg.connect(
            os.environ["BANCO_URL"],
            connect_timeout=3,
        )
    return _conexao


def automacao_configurada() -> bool:
    return bool(os.environ.get("AUTOMACAO_URL", "").strip())


def rota_rastros() -> str:
    destino = os.environ.get("RASTROS_DESTINO", "").strip()
    if destino == "hospedado":
        return "hospedada"
    return "local" if destino == "local" else "nenhuma"


def _sonda_banco() -> None:
    conexao().execute("SELECT 1")


def _sonda_objetos() -> None:
    objetos.cliente().head_bucket(Bucket=objetos.bucket())


def _sonda_automacao() -> None:
    if not automacao_configurada():
        return
    url = os.environ.get("AUTOMACAO_URL", "").strip()
    resposta = httpx.get(f"{url}/healthz", timeout=3.0)
    resposta.raise_for_status()


def _sonda_rastros() -> None:
    rota = rota_rastros()
    if rota == "hospedada":
        return
    if rota == "nenhuma":
        raise RuntimeError(
            "nenhuma rota de rastros configurada — RASTROS_DESTINO está vazia"
        )
    resposta = httpx.get(os.environ["RASTROS_URL"], timeout=3.0)
    resposta.raise_for_status()


DEPENDENCIAS = {
    "banco": _sonda_banco,
    "objetos": _sonda_objetos,
    "automacao": _sonda_automacao,
    "rastros": _sonda_rastros,
}


# ── as rotas ─────────────────────────────────────────────────────────────────


@app.get("/health")
def saude() -> dict:
    """Verifica cada dependência e diz qual falhou sem derrubar a API."""
    global _conexao
    estado: dict[str, str] = {"api": "ok"}
    for nome, sonda in DEPENDENCIAS.items():
        try:
            sonda()
            estado[nome] = "ok"
        except Exception:  # noqa: BLE001 — traduzir falhas em estado é o trabalho da rota
            if nome == "banco":
                _conexao = None
            estado[nome] = "falhou"
    if not automacao_configurada():
        estado["automacao"] = "não configurada — fluxo em Python"
    if rota_rastros() == "hospedada":
        estado["rastros"] = "rota hospedada, não conferida aqui"
    pronto = not any(valor.startswith("falhou") for valor in estado.values())
    return {"pronto": pronto, "detalhe": estado}


@app.post("/decidir")
def rota_decidir(caso: Caso) -> Decisao:
    return decidir(caso.texto, caso.prioridade)
