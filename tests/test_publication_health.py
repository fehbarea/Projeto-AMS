from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from api import principal


def test_health_reports_dependencies_and_optional_routes(
        monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        principal,
        "DEPENDENCIAS",
        {nome: lambda: None for nome in ("banco", "objetos", "automacao", "rastros")},
    )
    monkeypatch.setattr(principal, "automacao_configurada", lambda: False)
    monkeypatch.setattr(principal, "rota_rastros", lambda: "hospedada")

    resposta = TestClient(principal.app).get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {
        "pronto": True,
        "detalhe": {
            "api": "ok",
            "banco": "ok",
            "objetos": "ok",
            "automacao": "não configurada — fluxo em Python",
            "rastros": "rota hospedada, não conferida aqui",
        },
    }


def test_health_marks_failed_dependencies_without_failing_the_route(
        monkeypatch: pytest.MonkeyPatch) -> None:
    def falhar() -> None:
        raise RuntimeError("dependência indisponível")

    monkeypatch.setattr(
        principal,
        "DEPENDENCIAS",
        {
            "banco": lambda: None,
            "objetos": falhar,
            "automacao": lambda: None,
            "rastros": falhar,
        },
    )
    monkeypatch.setattr(principal, "automacao_configurada", lambda: False)
    monkeypatch.setattr(principal, "rota_rastros", lambda: "nenhuma")

    resposta = TestClient(principal.app).get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {
        "pronto": False,
        "detalhe": {
            "api": "ok",
            "banco": "ok",
            "objetos": "falhou",
            "automacao": "não configurada — fluxo em Python",
            "rastros": "falhou",
        },
    }
