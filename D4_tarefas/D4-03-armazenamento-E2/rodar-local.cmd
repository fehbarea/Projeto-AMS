@echo off
REM rodar-local.cmd -- Demonstracao 01 contra o servico LOCAL do compose.
REM
REM Nao ha nada a configurar: o rodar.py usa os valores padrao do
REM compose-com-objetos.yml (servico que so existe nesta maquina e
REM desaparece no "docker compose down -v").
REM
REM Suba o servico antes:
REM     docker compose -f compose-com-objetos.yml up -d objetos

python "%~dp0rodar.py" --destino local
