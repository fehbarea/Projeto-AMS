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

R: Para a linha de base, a largura do intervalo de 95% é 0,2167, ou
21,67 pontos percentuais (de 61,67% a 83,33%). Para a variante B, é
0,2333, ou 23,33 pontos percentuais (de 60,00% a 83,33%).

**2. Os intervalos das duas variantes se sobrepõem?**

R: Sim. O intervalo da linha de base é [61,67%; 83,33%] e o da variante B
é [60,00%; 83,33%]. A região comum é [61,67%; 83,33%].

**3. Com metade dos casos, quanto a largura cresceu?**

R: Com 30 casos, a largura da linha de base passou de 0,2167 para 0,3000,
um aumento de aproximadamente 38,5% (×1,38). Para a variante B, passou
de 0,2333 para 0,3000, um aumento de aproximadamente 28,6% (×1,29).
A razão média foi ×1,34, próxima de √2 (≈1,41), como esperado ao reduzir
a amostra pela metade.

**4. O que essa largura permite afirmar ao seu cliente?**

R: As estimativas de acerto são 73,33% para a linha de base e 71,67% para
a variante B, mas os intervalos são amplos e se sobrepõem. Portanto, estes
resultados não permitem afirmar que uma versão seja melhor. Na comparação
pareada, a diferença B − linha de base foi −1,67 ponto percentual, com
IC 95% de [−8,33; +3,33], que inclui zero. A conclusão responsável é que,
com estes 60 casos, ainda não há evidência suficiente para distinguir o
desempenho das versões; seria preciso ampliar a avaliação para reduzir a
incerteza.
