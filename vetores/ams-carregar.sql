-- Etapa 2: carrega os 50 trechos AMS e seus vetores.
-- Os CSVs ficam nesta mesma pasta; rode com D4_tarefas/D4-02-laboratorios-E2/rodar-sql.py.

BEGIN;

CREATE TEMP TABLE trechos_carregados (
    id integer PRIMARY KEY,
    caminho text,
    trecho text,
    criado_em date
);

CREATE TEMP TABLE vetores_carregados (
    id integer PRIMARY KEY,
    vetor text
);

\copy trechos_carregados FROM 'ams-trechos.csv' WITH (FORMAT csv, HEADER true)
\copy vetores_carregados FROM 'ams-vetores.csv' WITH (FORMAT csv, HEADER true)

DO $$
BEGIN
    IF (SELECT count(*) FROM trechos_carregados) <> 50 THEN
        RAISE EXCEPTION 'Esperados 50 trechos AMS no CSV';
    END IF;
    IF (SELECT count(*) FROM vetores_carregados) <> 50 THEN
        RAISE EXCEPTION 'Esperados 50 vetores AMS no CSV';
    END IF;
    IF EXISTS (
        SELECT id FROM trechos_carregados
        EXCEPT
        SELECT id FROM vetores_carregados
    ) OR EXISTS (
        SELECT id FROM vetores_carregados
        EXCEPT
        SELECT id FROM trechos_carregados
    ) THEN
        RAISE EXCEPTION 'Os IDs dos trechos e vetores não correspondem';
    END IF;
END
$$;

DELETE FROM documentos
WHERE caminho IN (SELECT caminho FROM trechos_carregados);

INSERT INTO documentos (caminho, trecho, criado_em, vetor)
SELECT t.caminho, t.trecho, t.criado_em::timestamptz, v.vetor::vector
FROM trechos_carregados AS t
JOIN vetores_carregados AS v USING (id);

SELECT count(*) AS trechos_ams_carregados
FROM documentos
WHERE caminho LIKE 'brutos/ams-%.txt';

COMMIT;
