# Protocolo de avaliação do projeto — modelo para preencher

<!--
Como usar: copie este arquivo para a raiz do seu repositório como
`protocolo-avaliacao.md` e preencha cada seção RESPONDENDO NOS
COLCHETES — apague os guias `[responda aqui]` conforme responde, e
MANTENHA as perguntas e os títulos: é o que torna o documento audível
por quem não o escreveu. A seção 3 é obrigatória com as três
declarações declaradas nela. No fim do arquivo há UM PROTOCOLO
PREENCHIDO, de outro domínio — é referência de FORMA, não para copiar
números: quando o seu estiver pronto, apague a seção do exemplo.
-->

**Projeto:** Assistente de Manutenção Segura (manutenção industrial) **Autor:** Felipe Alves Barea

Este documento declara, ANTES de qualquer resultado, como este projeto
será julgado. Ele é normativo: a entrega final da D3, o Contrato de
Entrada da D4 e as decisões de melhoria das disciplinas seguintes
passam por aqui.

## 1. Métrica primária

<!-- Definição operacional exata. As três perguntas: COMO se calcula
(a fórmula ou o procedimento, sem ambiguidade), SOBRE QUAL conjunto,
e O QUE conta como sucesso. "Dar boas respostas" não é métrica. -->

[Como se calcula: para cada um dos 60 casos, compara-se a decisão do agente com a coluna `acao_correta`; conta-se quantas coincidem e divide-se por 60. 
Conjunto: O conjunto possui 60 casos distribuidos da seguinte forma: 32 para seguir operando, 14 para parar e 14 para inspecionar, sendo 24 casos com falha prévia registrada]

## 2. Métricas secundárias

<!-- CUSTO por caso (o que entra na conta: tokens? chamadas de
ferramenta? horas de máquina? — declare a unidade e como se mede),
LATÊNCIA por percentis (p50 e p95 — como medida, sobre quantas
invocações), e UMA métrica de qualidade específica do seu domínio.
A D4 usa exatamente estas definições dela: definição vaga aqui produz
comparação inútil lá. -->

- **Custo por caso**: soma dos valores cobrados por chamadas a modelos e
  ferramentas externas durante a avaliação, dividida pelo número de casos.
  Unidade: R$ por caso. As variantes avaliadas atualmente são regras locais
  em Python e não fazem chamadas pagas; portanto, o custo medido é R$ 0,00
  por caso. O consumo local não é monetizado.
- **Latência**: p50 e p95 do tempo de cada chamada à função de decisão,
  medido em microssegundos. Cada coleta c  ontém 3.000 decisões (50 passagens pelos 60 casos); 
  Utilizasse p50 e p95, sem usar a média como medida de qualidade.A 
  decisão. O notebook atual registra esses tempos para a linha de base A; a mesma coleta deve ser feita para cada variante comparada.
- **Qualidade específica do domínio**: número de casos
  com `falhou_depois = 1` em que o agente recomendou `seguir_operando`,
  dividido pelo total de casos com `falhou_depois = 1` no conjunto de
  avaliação. No conjunto atual, são 24 casos de falha; a meta é 0/24
  (0%). Reporta-se também a contagem, por exemplo, `1/24`, para deixar
  explícito o denominador. Esta métrica captura o erro de segurança que a
  primária trata como qualquer outro erro: liberar uma máquina que falhou.

## 3. Unidade experimental e não determinismo

<!-- Este protocolo adota a escolha declarada da disciplina. As três
declarações abaixo FICAM no documento — o que você preenche é a
resposta de cada pergunta, depois de cada declaração. -->

- **A unidade experimental é o caso de teste.** Repetições da mesma
  entrada são combinadas numa métrica por caso antes de qualquer teste.
- **Repetições e não determinismo** — As regras atuais são determinísticas, ou seja, com a mesma entrada, estado       inicial e histórico, produzem a mesma decisão. Por isso, não se aplica temperatura nem semente aleatória.
- **Pseudorreplicação é falha fatal**: declarar 60 casos × 5 execuções
  como 300 observações infla os graus de liberdade e valida melhorias
  que são ruído.

Um caso é uma linha do conjunto de avaliação, identificada por `id_caso`,
com leituras da máquina, rótulo da ação correta do agente `acao_correta` e se máquina falhou `falhou_depois`. 
Os 60 casos são avaliados em ordem cronológicas e não são independentes, decisões anteriores podem
alterar o estado usado nos casos seguintes, e falhas recentes da mesma
família de máquina podem afetar mais de um caso. Portanto, a unidade
experimental continua sendo o caso, mas a comparação representa o desempenho nesta sequência e neste conjunto.
O conjunto mistura 30 casos da reserva da D2 com 30 casos sintéticos de ampliação, então os resultados também não devem
ser generalizados como se fossem uma amostra aleatória de máquinas reais.

## 4. Conjunto de avaliação

<!-- Quantos casos hoje, como foram construídos (de onde vieram as
entradas, quem rotulou, o que conta como rótulo correto), como será
ampliado na D7. QUAL arquivo é o conjunto de espera — o que só se olha
no fim — e como você evita vazamento (nenhum ajuste de variante
olhando o conjunto de teste). -->

Os novos casos foram baseados no pré existentes e nos padrões que eu consegui identificar, como, para o rótulo parar_para_manutencao é acionado quando os sensores estão acima do limite, o inspecionar_antes_de_operar se apresenta erros frequentes e a idade da máquina junto com sensores proximos ao limite e seguir_operando quando não apresentar alteraçoes.

## 5. Procedimento de comparação

<!-- Qual teste estatístico você usa para comparar duas versões. Pareado
(as duas versões sobre os MESMOS casos — o padrão da disciplina) ou não.
Nível de significância. Como reporta o tamanho de efeito (a diferença em
pontos percentuais) e o intervalo de confiança (por reamostragem, com a
semente). Lembre: com menos de 25 pares discordantes, o teste pareado é
o binomial exato. -->

As variantes são avaliadas sobre os mesmos 60 casos, e a diferença é calculada caso a caso como acerto da variante B
menos acerto da linha de base A. A métrica final é a diferença da taxa de acerto em pontos percentuais.

O teste estatístico é o binomial exato sobre os pares discordantes,
porque há menos de 25 discordâncias no conjunt, 3 casos discordantes, sendo 2 favoráveis a A e 1 favorável a B. O nível de significância é 5%. Na comparação atual, o p-valor é 1,0000. A
variante B acertou 43/60 casos (71,67%) e a variante A acertou 44/60
(73,33%), resultando em uma diferença observada de -1,67 pontos
percentuais.

O tamanho de efeito é reportado pela diferença em pontos percentuais. O intervalo de confiança da
diferença é obtido por reamostragem pareada dos 60 vetores de acertos de A e B com reposição, nível de confiança de 95% e semente 20260901. O intervalo atual é [-8,33; +3,33] pontos percentuais.
A reamostragem calcula diretamente a distribuição da diferença B - A, em vez de comparar dois intervalos separados.

## 6. Tamanho de amostra necessário

<!-- Qual é a melhoria MÍNIMA de interesse do projeto (em pontos
percentuais), e quantos casos ela exige com poder de 80% e significância
de 5% — com o kit da disciplina (`comum/amostra.py`, função
`casos_para_diferenca`), nos dois desenhos. A implicação: o que esta
conta diz sobre as afirmações que o tamanho atual do seu conjunto
sustenta. -->

Melhoria mínima de interesse: +5 pontos percentuais sobre a taxa de
acerto da variante A. A taxa atual é 73,33%. Com poder de
80%, significância bilateral de 5% e correlação assumida de 0,70, o kit
(`casos_para_diferenca`) exige aproximadamente **352 casos pareados** —
ou **1.150 casos por versão, isto é, 2.300 avaliações**, no desenho não
pareado.

Para o tamanho observado atualmente, o poder estimado para detectar uma
melhoria de cinco pontos com 60 casos pareados é de apenas 20,7%. Assim,
os 60 casos não são suficientes para provar ou descartar uma melhoria
deste porte de forma confiável. Mesmo uma diferença tão pequena quanto
a diferença observada atualmente, de 1,67 pontos percentuais em favor de
A, exigiria aproximadamente 3.255 casos pareados pelo mesmo modelo; por
isso, essa magnitude não deve ser interpretada como evidência substancial
de superioridade.

O conjunto atual sustenta apenas uma estimativa inicial do desempenho e
de diferenças próximas ao ruído amostral. Para decisões sobre melhorias
práticas mínimas de interesse, ele precisa ser ampliado, preferencialmente
para cerca de 300 casos ou mais na forma pareada.

## 7. Critério de decisão

<!-- A FRASE que define quando uma versão nova substitui a anterior. No
formato da frase de conclusão: (1) a diferença observada, com a unidade;
(2) o intervalo, com o nível de confiança; (3) sobre quantos casos, e
como foram obtidos; (4) o que isso permite ou não permite decidir. O
desfecho "o intervalo inclui o zero" tem ação própria no seu critério:
não trocar — e decidir se vale ampliar o conjunto. -->

A variante B substitui a variante A somente quando a diferença pareada
B - A for favorável, o intervalo de 95% não incluir o zero e o custo
por caso não aumentar em relação a A. Nesta comparação atual: a variante
B acertou 1,67 ponto percentual a menos que a variante A, com IC 95%
de [-8,33; +3,33] por reamostragem sobre 60 casos pareados obtidos do
mesmo conjunto rotulado.

Como o intervalo inclui o zero, não há evidência suficiente para trocar
de versão, mesmo sem diferença significativa pelo binomial exato
(p = 1,0000). Ambas as variantes têm custo monetizado de R$ 0,00 por
caso, mas esse resultado não constitui vantagem suficiente para substituir
a regra A. A ação apropriada é manter a variante A e ampliar o conjunto
de avaliação antes de uma nova decisão.

## 8. Riscos de medição conhecidos

<!-- O que pode fazer o SEU número mentir. Os que a disciplina ensinou:
variantes tímidas (diferença real menor que o ruído), vazamento de
conjunto de teste (ajustar olhando o teste invalida a medição),
comparações múltiplas (testar 20 variantes e escolher a melhor fabrica
um vencedor por acaso), pseudorreplicação, latência reportada por média.
Quais valem para o seu projeto, e o que você faz a respeito de cada um. -->

- **Variantes tímidas**: uma melhoria real menor que o ruído pode não ser
  detectada com 60 casos. Com 20,7% de poder para uma melhoria de +5
  pontos, o desfecho atual é "não sei ainda", não uma confirmação de
  ausência de diferença. A nova variante só será considerada após ampliar
  o conjunto.
- **Pseudorreplicação**: as 50 passagens usadas na medição de latência
  não serão tratadas como 3.000 casos independentes. Nos testes de acerto,
  cada linha `id_caso` é uma observação pareada; no máximo, as repetições
  são resumidas por caso antes da análise.
- **Latência por média**: a média da latência não é usada como medida
  central, pois pode ser afetada por outliers. O relatório usa p50 e p95
  por decisão, mantendo o conjunto de 3.000 coletas separado da métrica
  de acerto.
- **Dependência entre casos**: o conjunto é uma sequência cronológica e o
  estado da frota faz com que casos não sejam totalmente independentes.
  Isso exige cautela ao converter os resultados em poder ou intervalos
  referentes a máquinas novas. A unidade continua sendo o caso, mas as
  conclusões são limitadas a esta sequência e a este conjunto.
- **Baixa representatividade**: o conjunto atual combina 30 casos de
  referência com 30 casos sintéticos. Os resultados não devem ser
  generalizados automaticamente como desempenho em máquinas reais. Novos
  casos devem incluir diversidade suficiente de tipos de máquina, épocas
  e condições antes de decisões de implantação.

---
