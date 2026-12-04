"""Comparação pareada de duas variantes sobre os mesmos casos — o teste do E4-B1.

Para que serve
--------------
O laboratório "meu agente melhorou?" (lab-06, D3-E4 slides 6 a 8) roda as
duas variantes sobre o MESMO conjunto de casos e pergunta se o desacordo
entre elas é grande demais para o acaso. Este módulo é a função que o
pacote traz, com a exigência que a pesquisa P02 impôs ao kit:

  - com poucos pares discordantes, a aproximação qui-quadrado descontrola
    a taxa de falso alarme, e o teste correto é o BINOMIAL EXATO
    (D3-E3 slide 31). A função conta os discordantes, escolhe pelo limiar
    `LIMIAR_EXATO` e devolve no RESULTADO qual das duas versões usou — o
    slide 6 do D3-E4 manda o aluno conferir, e conferir exige que o valor
    esteja no resultado, não só impresso;
  - devolve também a tabela de contingência completa, as quatro casas,
    porque o slide 8 do D3-E4 a exibe e o laboratório a pede;
  - devolve a diferença de taxas (tamanho de efeito em pontos), porque o
    p-valor nunca viaja sozinho (D3-E3 slide 32).

A conta fica à vista de propósito: o exato soma as probabilidades binomiais
com `math.comb` e o aproximado calcula o qui-quadrado de McNemar e converte
em p-valor com `math.erfc` — nenhuma função pronta de biblioteca, porque o
ponto pedagógico do slide 31 do D3-E3 é a turma ver a escolha acontecer.

Com zero discordâncias as duas versões não se distinguem por definição: o
teste exato é reportado com p-valor 1, sem dividir por zero em nenhum lugar.

Depende só da biblioteca padrão.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

LIMIAR_EXATO = 25
"""A aproximação qui-quadrado só é confiável a partir deste número de pares
discordantes; abaixo dele, o binomial exato. É o número que o slide 31 do
D3-E3 cita ("exige pelo menos 25 pares discordantes") e a P02 referencia."""

EXATO = "binomial_exato"
APROXIMADO = "qui_quadrado_aproximado"
"""Os rótulos que o campo `teste` devolve — os nomes que o aluno reporta."""


@dataclass(frozen=True)
class TabelaDeContingencia:
    """As quatro casas da comparação pareada, na leitura do slide 8 do D3-E4.

    `so_a` são os casos em que a versão A acertou e a B errou; `so_b`, o
    contrário. Só essas duas casas informam o teste — as de concordância
    descartam-se porque não dizem qual versão é melhor.
    """

    ambos_acertam: int
    so_a: int
    so_b: int
    ambos_erram: int

    @property
    def casos(self) -> int:
        return self.ambos_acertam + self.so_a + self.so_b + self.ambos_erram

    @property
    def discordantes(self) -> int:
        return self.so_a + self.so_b

    @property
    def taxa_a(self) -> float:
        return (self.ambos_acertam + self.so_a) / self.casos

    @property
    def taxa_b(self) -> float:
        return (self.ambos_acertam + self.so_b) / self.casos

    def como_tabela(self) -> str:
        """A tabela no formato do slide 8 do D3-E4, pronta para colar."""
        cabecalho = "|                | B acertou | B errou | total |"
        separador = "|----------------|----------:|--------:|------:|"
        linha_a = f"| **A acertou**  | {self.ambos_acertam:>9} | {self.so_a:>7} | {self.ambos_acertam + self.so_a:>5} |"
        linha_b = f"| **A errou**    | {self.so_b:>9} | {self.ambos_erram:>7} | {self.so_b + self.ambos_erram:>5} |"
        linha_t = f"| **total**      | {self.ambos_acertam + self.so_b:>9} | {self.so_a + self.ambos_erram:>7} | {self.casos:>5} |"
        return "\n".join([cabecalho, separador, linha_a, linha_b, linha_t])


@dataclass(frozen=True)
class Comparacao:
    """O resultado da comparação pareada.

    `teste` diz qual versão rodou (`EXATO` ou `APROXIMADO`) — é o campo que
    o passo 3 do lab-06 manda conferir. `estatistica` é o qui-quadrado no
    aproximado e `None` no exato, cuja estatística é a própria contagem de
    discordâncias do lado menos favorecido. `diferenca` é taxa B menos taxa
    A, em pontos: o tamanho de efeito que acompanha o p-valor.
    """

    tabela: TabelaDeContingencia
    teste: str
    p_valor: float
    discordantes: int
    diferenca: float
    estatistica: float | None


def comparar(acertos_a: Sequence[int], acertos_b: Sequence[int]) -> Comparacao:
    """Compara duas variantes avaliadas sobre os MESMOS casos.

    Cada argumento é um vetor de zeros e uns, um por caso, na mesma ordem
    para as duas versões — o formato que o conjunto rotulado de cada aluno
    já tem. Devolve a `Comparacao` com a tabela, o teste escolhido, o
    p-valor e a diferença de taxas.

    Levanta `ValueError` com mensagem clara se os vetores tiverem tamanhos
    diferentes ou se algum valor não for 0 nem 1.
    """
    a = list(acertos_a)
    b = list(acertos_b)
    if len(a) != len(b):
        raise ValueError(
            f"as duas variantes precisam ter avaliado o mesmo número de casos; "
            f"recebi {len(a)} casos da versão A e {len(b)} da versão B"
        )
    if not a:
        raise ValueError("os vetores estão vazios — não há o que comparar")
    if any(valor not in (0, 1) for valor in a) or any(valor not in (0, 1) for valor in b):
        raise ValueError(
            "os vetores de acertos só podem conter 0 (errou) e 1 (acertou); "
            "métrica contínua compara-se por reamostragem ou por permutação"
        )

    tabela = TabelaDeContingencia(
        ambos_acertam=sum(1 for x, y in zip(a, b) if x == 1 and y == 1),
        so_a=sum(1 for x, y in zip(a, b) if x == 1 and y == 0),
        so_b=sum(1 for x, y in zip(a, b) if x == 0 and y == 1),
        ambos_erram=sum(1 for x, y in zip(a, b) if x == 0 and y == 0),
    )
    discordantes = tabela.discordantes

    if discordantes < LIMIAR_EXATO:
        p_valor, estatistica = _binomial_exato(tabela.so_a, tabela.so_b)
        return Comparacao(tabela=tabela, teste=EXATO, p_valor=p_valor,
                          discordantes=discordantes, diferenca=tabela.taxa_b - tabela.taxa_a,
                          estatistica=estatistica)
    qui2 = (tabela.so_b - tabela.so_a) ** 2 / discordantes
    return Comparacao(tabela=tabela, teste=APROXIMADO, p_valor=p_valor_aproximado(tabela.so_a, tabela.so_b),
                      discordantes=discordantes, diferenca=tabela.taxa_b - tabela.taxa_a,
                      estatistica=qui2)


def p_valor_aproximado(so_a: int, so_b: int) -> float:
    """O p-valor que a aproximação qui-quadrado daria para estas discordâncias.

    Serve ao lado a lado que mostra por que o limiar existe: o laboratório
    (e o teste de falso alarme do kit) apresenta o que a versão aproximada
    ACUSARIA mesmo quando a escolha correta foi o exato. Qui-quadrado de
    McNemar com 1 grau de liberdade: p bilateral = erfc(√(χ²/2)).
    """
    n = so_a + so_b
    if n == 0:
        return 1.0
    qui2 = (so_b - so_a) ** 2 / n
    return math.erfc(math.sqrt(qui2 / 2.0))


def _binomial_exato(so_a: int, so_b: int) -> tuple[float, float | None]:
    """O p-valor bilateral do teste binomial exato sobre os discordantes.

    Sob a hipótese de igualdade, cada discordância favorece A ou B com
    probabilidade 1/2; o p-valor é a probabilidade de um desequilíbrio tão
    grande quanto o observado (ou maior) em qualquer direção — duas vezes a
    cauda do lado menos favorecido, com teto em 1.
    """
    n = so_a + so_b
    if n == 0:
        return 1.0, None
    k = min(so_a, so_b)
    cauda = sum(math.comb(n, i) for i in range(k + 1)) / 2.0**n
    return min(1.0, 2.0 * cauda), None
