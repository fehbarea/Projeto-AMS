"""Testes do exercício de entropia cruzada — a prova de que a conta da perda está certa.

Como usar (da pasta do laboratório):
    python -m pytest teste.py -q

O que cada família confere:

  1. OS TRÊS VALORES DO SLIDE — o confiante e correto paga pouco, o
     inseguro paga mais, o confiante e errado paga muito;
  2. A ASSIMETRIA — pagar 22 vezes mais por confiança equivocada é o
     desenho da perda, não acaso (o NOTAS do slide 9);
  3. O MÍNIMO — prever q e medir contra q devolve a entropia de q, e a
     distribuição uniforme custa log(4).

Se os testes falham citando `...` (Ellipsis), a TAREFA ainda está em
branco — esse é o estado de partida.
"""

from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path

import numpy as np

_AQUI = Path(__file__).resolve().parent

_spec = importlib.util.spec_from_file_location("esqueleto", _AQUI / "esqueleto.py")
esqueleto = importlib.util.module_from_spec(_spec)
sys.modules["esqueleto"] = esqueleto
_spec.loader.exec_module(esqueleto)  # type: ignore[union-attr]

# -log(q[classe certa]) para as três previsões do slide 9
VALORES_DO_SLIDE = {"confiante": -math.log(0.90),
                    "insegura": -math.log(0.30),
                    "errada": -math.log(0.10)}


# --- 1. os três valores do slide ---------------------------------------------

def test_os_tres_valores_do_slide():
    for nome, esperado in VALORES_DO_SLIDE.items():
        obtido = esqueleto.entropia_cruzada(esqueleto.verdadeira,
                                            getattr(esqueleto, nome))
        assert obtido is not None, "a TAREFA ainda está em branco"
        assert abs(float(obtido) - esperado) < 1e-9, (
            f"{nome}: deu {float(obtido):.6f}; o esperado é {esperado:.6f} "
            "(-log da probabilidade dada à classe certa)")


def test_a_ordem_e_confiante_menor_que_insegura_menor_que_errada():
    valores = {nome: float(esqueleto.entropia_cruzada(
                   esqueleto.verdadeira, getattr(esqueleto, nome)))
               for nome in VALORES_DO_SLIDE}
    assert valores["confiante"] < valores["insegura"] < valores["errada"], (
        "a ordem dos custos mudou — a conta não é -soma(p * log(q))?")


# --- 2. a assimetria ------------------------------------------------------------

def test_o_confiante_e_errado_paga_muito_mais():
    confiante = float(esqueleto.entropia_cruzada(esqueleto.verdadeira,
                                                 esqueleto.confiante))
    errado = float(esqueleto.entropia_cruzada(esqueleto.verdadeira,
                                              esqueleto.errada))
    assert errado / confiante > 20.0, (
        f"o confiante e errado pagou só {errado / confiante:.1f} vezes mais; "
        "o desenho da perda pune a confiança equivocada em ~22 vezes")


# --- 3. o mínimo -------------------------------------------------------------------

def test_prever_a_propria_distribuicao_devolve_a_entropia_dela():
    entropia_confiante = -float(np.sum(
        esqueleto.confiante * np.log(esqueleto.confiante)))
    obtido = float(esqueleto.entropia_cruzada(esqueleto.confiante,
                                              esqueleto.confiante))
    assert abs(obtido - entropia_confiante) < 1e-9, (
        "o mínimo da entropia cruzada é a entropia da distribuição "
        "verdadeira (slide 8)")


def test_a_distribuicao_uniforme_custa_log_de_4():
    uniforme = np.array([0.25, 0.25, 0.25, 0.25])
    obtido = float(esqueleto.entropia_cruzada(esqueleto.verdadeira, uniforme))
    assert abs(obtido - math.log(4.0)) < 1e-9, (
        f"deu {obtido:.6f}; a classe certa com 1/4 de chance custa "
        f"{math.log(4.0):.6f}")
