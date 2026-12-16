-- Etapa 1: habilita pgvector e cria a tabela usada pelos trechos AMS.
-- Requer a imagem pgvector/pgvector no serviço banco.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS documentos (
    id bigserial PRIMARY KEY,
    caminho text NOT NULL,
    trecho text NOT NULL,
    criado_em timestamptz NOT NULL DEFAULT now(),
    vetor vector(384)
);
