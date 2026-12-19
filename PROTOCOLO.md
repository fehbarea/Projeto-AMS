# Protocolo mínimo de avaliação do modelo

**Uma página, quatro campos, quinze minutos.** Este documento é a rota de
contingência do laboratório 05 (D4-E3 slide 27): o item 5 pede os percentis
calculados com a definição que **você** escreveu no protocolo da disciplina
anterior. Quem trouxe esse protocolo usa o dele — este documento não o
substitui. Quem não trouxe, preenche este em quinze minutos e segue: a falta
do protocolo vira nota na entrega, nunca bloqueio de laboratório.

**Copie este arquivo para a raiz do seu projeto com o nome `PROTOCOLO.md`,
marque as suas escolhas trocando `[ ]` por `[x]` e preencha os espaços.**
O `medir.py` e o `teste-lab05.py` leem exatamente estas marcações — um campo sem
marcação para o programa com um diagnóstico, e não com uma definição
inventada por ele.

---

## 1. Unidade de custo — em que eu conto o consumo do modelo

*(marque UMA)*

- [x] tokens (entrada e saída, contados separadamente)
- [ ] requisições (cada chamada vale uma)
- [ ] horas de máquina (o que conta é o tempo de pé, não o uso)
- [ ] outra: ________________________________

Para esta comparação, cada pergunta enviada ao modelo conta como uma
requisição; isso mede volume de chamadas, não o custo monetário por token.

*Por que existe: comparar duas origens em unidades diferentes não compara
nada — é o erro que a ficha de custo da disciplina chama de "preço sem
volume ao lado".*

&nbsp;

## 2. Composição da latência — o que entra no número que eu chamo de latência

*(marque TODOS os que entram na sua conta)*

- [x] só a chamada ao modelo (do envio do pedido até a resposta pronta)
- [x] a validação da entrada (o cliente monta o corpo do pedido antes da chamada; não valida o esquema)
- [ ] a espera na fila do serviço (tempo de resposta menos tempo de processamento)

O cronômetro do cliente começa antes de montar o corpo e termina após receber
a resposta. Portanto, inclui essa preparação, a chamada e eventuais esperas
de repetição do cliente; não mede separadamente a fila do servidor.

*Por que existe: "latência" sem definição muda de significado entre duas
pessoas — e a diferença entre as origens pode estar na fila, não no modelo.*

&nbsp;

## 3. Como calculo o p50 e o p95 sobre a amostra

*(marque UMA — é ESTA definição que o `medir.py` usa e o `teste-lab05.py` confere)*

- [ ] interpolado: o percentil cai entre duas medições e é a média ponderada
      das duas (o mesmo que `statistics.quantiles(..., method="inclusive")`)
- [x] vizinho mais próximo por posto: ordena as vinte medições e toma a de
      posto 10 para o p50 e a de posto 19 para o p95

*Por que existe: as duas definições dão números diferentes sobre a mesma
amostra, e os dois são honestos — o que não é honesto é calcular de um jeito
e não dizer qual.*

&nbsp;

## 4. Premissa de concorrência — com quantas chamadas simultâneas eu medi

*(marque UMA)*

- [x] uma chamada por vez (sem outra chamada de modelo concorrente durante a medição)
- [ ] várias simultâneas: quantas? ________________

O `medir.py` envia uma pergunta por vez. Os containers de infraestrutura e
processos normais do sistema podem permanecer ativos, mas não há chamadas
concorrentes ao modelo nesta medição.

*Por que existe: um número de latência sem premissa de concorrência não
significa nada — é a quarta pergunta da folha do laboratório 05. A versão do
`medir.py` do pacote mede UMA chamada por vez; se você marcou "várias",
ajuste a premissa ou conduza as chamadas à mão, e diga qual foi.*
