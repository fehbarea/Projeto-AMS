# Conclusão — meu agente melhorou? (Laboratório 06)

Conjunto: C:\pos-agentes\Projeto-AMS\acertos.csv · 60 casos pareados · semente 20260901

Os números que a frase precisa (slide 10 do D3-E4), já medidos:

- tabela (slide 8): ambos acertam 42; só linha_de_base 2; só variante_b 1; ambos erram 15
- pares discordantes: 3 (1 favoráveis a variante_b, 2 favoráveis a linha_de_base)
- teste pareado: binomial_exato (p = 1.0000) — escolhido porque 3 < 25 discordantes
- diferença observada: variante_b -1.67 pontos percentuais sobre linha_de_base
- intervalo da diferença, 95%: [-8.33; +3.33] pontos
- desfecho (slide 9): O INTERVALO INCLUI O ZERO — os dados são compatíveis com não haver diferença: não trocar de versão; decidir se vale ampliar o conjunto. (incluir o zero NÃO prova que as versões são iguais — com esta amostra, não se distingue.)

## A frase de conclusão defensável (slide 10)

As quatro peças: (1) a diferença observada, com a unidade; (2) o
intervalo, com o nível; (3) sobre quantos casos, e como obtidos;
(4) o que isso permite ou não permite decidir. O formato está no
slide 11. Escreva a SUA frase, com os números acima:

R: Na avaliação dos 60 casos com a variante A e B a diferençãso foi de -1.67 pontos percentiuais sobre a A, sendo que o intervalo de confiança foi de [-8.33; +3.33], sendo assim, não é possível dizer que uma versão é melhor que a outra, pois a diferença pode ter sido apenas o acaso. 
