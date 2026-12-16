# Stack local e busca por similaridade

Execute os comandos no PowerShell, na raiz do repositório. O Docker Desktop
precisa estar aberto.

## 1. Configurar o `.env`

Se ainda não existir um `.env` na raiz, crie-o a partir do exemplo. O comando
preserva um arquivo já existente:

```powershell
if (-not (Test-Path .env)) {
    Copy-Item infra\.env.example .env
}
notepad .env
```

Para subir os containers, preencha `POSTGRES_PASSWORD`,
`OBJETOS_ACCESS_KEY` e `OBJETOS_SECRET_KEY`.
Use letras e números em `POSTGRES_PASSWORD`.

Para executar os SQLs pelo computador (fora dos containers), configure também
`BANCO_URL` no `.env`, com a senha do PostgreSQL e a porta publicada, será necessário na etapa 3:

```text
BANCO_URL=postgresql://postgres:SUA_SENHA@localhost:5432/projeto
```

Troque `SUA_SENHA` pela mesma senha de `POSTGRES_PASSWORD`. 

## 2. Subir os containers

```powershell
docker compose -f infra\docker-compose.yml --env-file .env up -d --build --wait
docker compose -f infra\docker-compose.yml --env-file .env ps
```

`banco`, `objetos` e `api` devem aparecer como `healthy`. Se a porta local
`5432` estiver ocupada, defina `PORTA_BANCO=5433` no `.env` e rode novamente, também troque na URL.

## 3. Criar a tabela e verificar o stack

O arquivo [`ams-criar-tabela.sql`](../vetores/ams-criar-tabela.sql) habilita
`vector` e cria a tabela `documentos`. Este comando lê o arquivo no computador
e envia o SQL pelo pipe (`|`) para o `psql` dentro do container `banco`.
`exec -T` mantém a entrada do pipe sem abrir um terminal interativo; `-f -`
instrui o `psql` a executar o SQL recebido:

```powershell
Get-Content vetores\ams-criar-tabela.sql | docker compose -f infra\docker-compose.yml --env-file .env exec -T banco psql -U postgres -d projeto -f -
```

Rode o verificador dentro do container da API:

```powershell
docker compose -f infra\docker-compose.yml --env-file .env exec api python scripts/verifica_stack.py
$LASTEXITCODE
```

Ele verifica se o banco responde, se `vector` está instalada e se o MinIO
responde. Código `0` significa que os três testes passaram; código `1` indica
uma falha e apresenta uma instrução de correção.

## 4. Gerar e carregar os vetores

O arquivo `vetores\ams-vetores.csv` contém os vetores dos 50 trechos. Se ele
precisar ser gerado ou atualizado, instale as dependências Python se ainda não
estiverem disponíveis no ambiente virtual:

```powershell
if (-not (Test-Path .venv)) {
    python -m venv .venv
}
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Depois, preencha `GEMINI_API_KEY` no `.env` e rode o gerador. A rota padrão usa
a API Gemini e consome cota (Etapa necessária apenas em caso de mudança no arquivo `ams-trechos.csv`, caso contrário, pule.):

```powershell
.\.venv\Scripts\python.exe scripts\gerar-vetores-ams.py
```

Carregue os trechos e vetores no banco:

```powershell
.\.venv\Scripts\python.exe D4_tarefas\D4-02-laboratorios-E2\rodar-sql.py vetores\ams-carregar.sql
```

O executor usa `BANCO_URL` do `.env`. O SQL confere que há 50 trechos e 50
vetores com IDs correspondentes antes de carregar os dados.

## 5. Buscar os cinco mais similares

```powershell
.\.venv\Scripts\python.exe D4_tarefas\D4-02-laboratorios-E2\rodar-sql.py vetores\ams-indexar-e-buscar.sql
```

O SQL cria um índice HNSW e mostra os cinco trechos mais próximos de
`brutos/ams-001.txt`, sem incluir o próprio trecho. Em seguida, mostra outra
busca limitada aos registros a partir de 2026.
