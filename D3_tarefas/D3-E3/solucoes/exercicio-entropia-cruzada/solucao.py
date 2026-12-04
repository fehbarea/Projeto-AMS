"""Entropia cruzada, calculada à mão. SOLUÇÃO COMENTADA (professor).

Nunca entra no pacote do aluno (o empacotador falha se `solucao.py` viajar).
É o esqueleto com a linha da TAREFA escrita.

A linha da entropia cruzada (slides 8 e 9 do D3-E3):

    return -np.sum(p * np.log(q))

Com a distribuição verdadeira concentrada numa alternativa (one-hot), a
soma só sobrevive no termo da classe certa e a conta se reduz a
`-log(q[classe certa])` — por isso os três números são o logaritmo
negativo da probabilidade que cada previsão deu à classe correta:

    confiante (q[1] = 0,90) → 0,105   paga pouco: acertou com convicção
    insegura  (q[1] = 0,30) → 1,204   paga mais: duvidou honestamente
    errada    (q[1] = 0,10) → 2,303   paga MUITO: convicção no lugar errado

A assimetria é o ponto do slide 9: treinar com esta perda pune a confiança
equivocada (2,303 ≈ 22× o custo do confiante e correto) muito mais que a
dúvida honesta. Dois cuidados que os testes guardam:

  - `entropia_cruzada(q, q)` devolve a entropia de q — o mínimo possível
    quando a previsão coincide com a verdadeira;
  - a função supõe probabilidades positivas em q: um zero em q com p > 0
    devolve infinito (custo de excluir por completo a classe certa).
"""

import numpy as np

verdadeira = np.array([0.0, 1.0, 0.0, 0.0])   # a classe certa é a 2ª
confiante   = np.array([0.05, 0.90, 0.03, 0.02])
insegura    = np.array([0.25, 0.30, 0.25, 0.20])
errada      = np.array([0.60, 0.10, 0.20, 0.10])


def entropia_cruzada(p, q):
    """O custo de prever q quando o certo é p: -Σ p·log(q)."""
    return -np.sum(p * np.log(q))


if __name__ == "__main__":
    for nome, q in (("confiante", confiante), ("insegura", insegura),
                    ("errada", errada)):
        print(nome, round(entropia_cruzada(verdadeira, q), 3))
