"""Conjuntos de demonstração do kit — os números de que o MEDICOES.md parte.

São vetores pequenos, determinísticos e sem rede, para o professor conferir
entregas sem refazer contas e para o aluno que chegou sem os próprios
vetores acompanhar o laboratório (o slide 6 do D3-E4 prevê isso: "quem
chegou sem os dois vetores usa o conjunto de demonstração do pacote").

O par A/B reproduz EXATAMENTE a tabela de contingência do slide 8 do
D3-E4: 60 casos, a versão A acerta 43 e a B acerta 48, com 11 pares
discordantes (8 favoráveis a B, 3 a A) — o exemplo que o professor lê em
sala. As latências são assimétricas de propósito: a média (cerca de 3,1 s)
fica bem acima do p50 (2,8 s), que é o aviso do primeiro sábado sobre
reportar latência por média.
"""

VERSAO_KIT = "1.0 (2026-09-01)"
"""A versão do kit que o MEDICOES.md reporta. Mude junto quando mudar conta."""

SEMENTE_DE_DEMONSTRACAO = 20260901
"""A semente com que o MEDICOES.md produziu os intervalos do gabarito.
Qualquer aluno que usar esta semente precisa reproduzir os mesmos números."""

# A composição do slide 8 do D3-E4, casa por casa.
AMBOS_ACERTAM = 40
SO_A_ACERTA = 3
SO_B_ACERTA = 8
AMBOS_ERRAM = 9

# Um valor por caso, na ordem da composição acima — zeros e uns, um por
# caso de teste, o formato que o conjunto rotulado de cada aluno já tem.
VETOR_A = (1,) * AMBOS_ACERTAM + (1,) * SO_A_ACERTA + (0,) * SO_B_ACERTA + (0,) * AMBOS_ERRAM
VETOR_B = (1,) * AMBOS_ACERTAM + (0,) * SO_A_ACERTA + (1,) * SO_B_ACERTA + (0,) * AMBOS_ERRAM

# Sessenta latências em segundos, congeladas a partir de uma lognormal
# (default_rng(20260901), arredondadas a uma casa) para o gabarito ser
# reproduzível sem rede e sem sorteio novo. Métrica contínua, para
# mostrar que taxa, custo médio e p95 saem do mesmo código de reamostragem.
LATENCIAS_SEGUNDOS = (
    2.9, 3.9, 4.8, 4.5, 2.6, 3.1,
    4.8, 2.1, 2.1, 4.3, 7.9, 0.5,
    2.8, 1.9, 3.4, 2.3, 2.7, 3.7,
    3.3, 4.5, 2.2, 1.7, 1.1, 2.8,
    2.6, 2.4, 3.7, 1.7, 2.3, 5.2,
    1.7, 2.2, 6.1, 9.3, 0.8, 1.4,
    2.9, 3.1, 2.8, 2.9, 0.7, 2.1,
    1.0, 1.7, 4.7, 2.3, 3.4, 2.0,
    5.4, 0.7, 4.2, 2.1, 2.3, 6.0,
    1.8, 4.8, 1.8, 5.0, 4.0, 3.5,
)
