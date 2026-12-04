# Anotações — Laboratório 05, o intervalo do meu número

Origem: acertos.csv · semente 20260901 · nível 0.95 — o passo 5
do slide 20, registrado sem ninguém copiar nada à mão.

| variante | casos | taxa | intervalo 95% | largura |
|---|---:|---:|---|---:|
| linha_de_base | 60 | 0.7333 | [0.6167; 0.8333] | 0.2167 |
| linha_de_base (metade) | 30 | 0.7667 | [0.6000; 0.9000] | 0.3000 |
| variante_b | 60 | 0.7167 | [0.6000; 0.8333] | 0.2333 |
| variante_b (metade) | 30 | 0.7667 | [0.6000; 0.9000] | 0.3000 |

A largura com metade dos casos cresceu, para cada variante; a razão média foi ×1.34, perto de raiz de dois (1.4142) — e não perto do dobro: é o erro padrão encolhendo com a raiz de n (slide 15). A razão de CADA variante oscila em volta do valor previsto, porque percentil de reamostragem em dados de 0 e 1 anda em degraus.

## As quatro perguntas do slide 21

**1. Qual a largura do intervalo da sua métrica principal?**

R:

**2. Os intervalos das duas variantes se sobrepõem?**

R:

**3. Com metade dos casos, quanto a largura cresceu?**

R:

**4. O que essa largura permite afirmar ao seu cliente?**

R:
