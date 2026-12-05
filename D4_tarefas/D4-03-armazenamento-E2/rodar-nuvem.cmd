@echo off
REM rodar-nuvem.cmd -- Demonstracao 01 contra o servico GERENCIADO (passo 3).
REM
REM O rodar.py pega as quatro variaveis do arquivo
REM credenciais-das-demonstracoes.env, que fica na pasta das demonstracoes
REM (pasta do professor; nao viaja em pacote). Variavel ja definida no
REM ambiente vence o arquivo, sempre.
REM
REM Se faltar algum valor, o programa diz QUAL falta e em que arquivo
REM preencher -- e lembra que a gravacao gravado/destino-nuvem.txt
REM substitui este passo inteiro.

python "%~dp0rodar.py" --destino nuvem
