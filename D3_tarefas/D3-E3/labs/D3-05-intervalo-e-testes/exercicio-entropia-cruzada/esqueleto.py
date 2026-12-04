"""Entropia cruzada, calculada à mão.

O código do slide 9 do D3-E3, com a função em branco. São quatro
distribuições e UMA linha para escrever — o laboratório inteiro é ver a
assimetria aparecer: o modelo confiante e correto paga pouco, o inseguro
paga mais, o confiante e ERRADO paga muito.

Como usar:
    1. complete a TAREFA (a linha da entropia cruzada, slide 9);
    2. rode:  python esqueleto.py
    3. confira:  python -m pytest teste.py -q

As três distribuições previstas são as do slide; a classe verdadeira é a
2ª alternativa. A exponencial desses números, num modelo de linguagem, é
o que se chama de perplexidade.
"""

import numpy as np

verdadeira = np.array([0.0, 1.0, 0.0, 0.0])   # a classe certa é a 2ª
confiante   = np.array([0.05, 0.90, 0.03, 0.02])
insegura    = np.array([0.25, 0.30, 0.25, 0.20])
errada      = np.array([0.60, 0.10, 0.20, 0.10])


def entropia_cruzada(p, q):
    """O custo de prever q quando o certo é p (slide 8 e 9 do D3-E3)."""
    ...  # TAREFA — uma linha: menos a soma de p vezes o logaritmo de q


if __name__ == "__main__":
    if entropia_cruzada(verdadeira, confiante) is None:
        raise SystemExit(
            "A TAREFA ainda está em branco — complete a função "
            "entropia_cruzada (uma linha, slide 9 do D3-E3) e rode de novo.")
    for nome, q in (("confiante", confiante), ("insegura", insegura),
                    ("errada", errada)):
        print(nome, round(entropia_cruzada(verdadeira, q), 3))
