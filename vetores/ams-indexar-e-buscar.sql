-- Etapa 3: cria o índice HNSW e busca os cinco vizinhos de um caso AMS.
-- O caso ams-001 é a referência; ele próprio fica fora dos resultados.

CREATE INDEX IF NOT EXISTS documentos_vetor_hnsw
    ON documentos USING hnsw (vetor vector_cosine_ops);

SELECT caminho,
       trecho,
       vetor <=> (
           SELECT vetor
           FROM documentos
           WHERE caminho = 'brutos/ams-001.txt'
       ) AS distancia
FROM documentos
WHERE caminho LIKE 'brutos/ams-%.txt'
  AND caminho <> 'brutos/ams-001.txt'
ORDER BY distancia ASC
LIMIT 5;

-- A mesma busca, restrita aos registros de 2026 em diante.
SELECT caminho,
       trecho,
       criado_em,
       vetor <=> (
           SELECT vetor
           FROM documentos
           WHERE caminho = 'brutos/ams-001.txt'
       ) AS distancia
FROM documentos
WHERE caminho LIKE 'brutos/ams-%.txt'
  AND caminho <> 'brutos/ams-001.txt'
  AND criado_em >= DATE '2026-01-01'
ORDER BY distancia ASC
LIMIT 5;
