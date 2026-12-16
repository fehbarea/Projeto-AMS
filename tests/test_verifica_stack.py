"""Testes do verificador da AO1 sem depender de serviços em execução."""

from __future__ import annotations

from types import SimpleNamespace

import psycopg
import pytest

from scripts import verifica_stack


class ConexaoFalsa:
    def __init__(self, resultado: tuple[object, ...]):
        self.resultado = resultado

    def __enter__(self) -> ConexaoFalsa:
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def execute(self, _consulta: str) -> SimpleNamespace:
        return SimpleNamespace(fetchone=lambda: self.resultado)


def test_banco_indisponivel_indica_como_corrigir(monkeypatch: pytest.MonkeyPatch) -> None:
    def indisponivel(*_args: object, **_kwargs: object) -> None:
        raise psycopg.OperationalError("conexão recusada")

    monkeypatch.setattr(verifica_stack.psycopg, "connect", indisponivel)

    item = verifica_stack.verificar_banco("postgresql://teste")

    assert item.ok is False
    assert item.remedio
    assert "banco" in item.remedio


def test_banco_responde_com_select_1(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        verifica_stack.psycopg,
        "connect",
        lambda *_args, **_kwargs: ConexaoFalsa((1,)),
    )

    item = verifica_stack.verificar_banco("postgresql://teste")

    assert item.ok is True
    assert "SELECT 1" in item.detalhe


def test_extensao_vector_ausente_traz_instrucao(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        verifica_stack.psycopg,
        "connect",
        lambda *_args, **_kwargs: ConexaoFalsa((False,)),
    )

    item = verifica_stack.verificar_extensao_vector("postgresql://teste", banco_ok=True)

    assert item.ok is False
    assert "CREATE EXTENSION" in item.remedio


def test_extensao_vector_ativa(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        verifica_stack.psycopg,
        "connect",
        lambda *_args, **_kwargs: ConexaoFalsa((True,)),
    )

    item = verifica_stack.verificar_extensao_vector("postgresql://teste", banco_ok=True)

    assert item.ok is True
    assert "ativa" in item.detalhe


def test_objetos_sem_credenciais_explica_o_que_configurar(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for nome in ("OBJETOS_URL", "OBJETOS_ACCESS_KEY", "OBJETOS_SECRET_KEY"):
        monkeypatch.delenv(nome, raising=False)

    item = verifica_stack.verificar_armazenamento_objetos()

    assert item.ok is False
    assert "OBJETOS_URL" in item.detalhe
    assert item.remedio


def test_objetos_responde_com_list_buckets(monkeypatch: pytest.MonkeyPatch) -> None:
    for nome, valor in (
        ("OBJETOS_URL", "http://objetos:9000"),
        ("OBJETOS_ACCESS_KEY", "chave-teste"),
        ("OBJETOS_SECRET_KEY", "segredo-teste"),
    ):
        monkeypatch.setenv(nome, valor)

    class ClienteFalso:
        def list_buckets(self) -> dict[str, list[dict[str, str]]]:
            return {"Buckets": [{"Name": "projeto"}]}

    monkeypatch.setattr(
        verifica_stack.objetos,
        "cliente",
        lambda: ClienteFalso(),
    )

    item = verifica_stack.verificar_armazenamento_objetos()

    assert item.ok is True
    assert "1 bucket" in item.detalhe
