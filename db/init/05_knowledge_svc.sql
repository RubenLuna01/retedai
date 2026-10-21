-- Knowledge service storage (SCRUM-33). Safe to reapply to an existing database.
-- Only the Knowledge service reads or writes this schema; other stores are
-- referenced by ID only, never by foreign key.

-- One row per runbook, doc, or past case.
CREATE TABLE IF NOT EXISTS knowledge_svc.documents (
    id            UUID PRIMARY KEY,
    source_type   VARCHAR(20) NOT NULL
        CHECK (source_type IN ('runbook', 'past_case', 'doc')),
    source_ref    VARCHAR(255),          -- e.g. the case UUID for a past case (no FK)
    title         VARCHAR(300) NOT NULL,
    content       TEXT NOT NULL,
    allowed_roles TEXT[] NOT NULL DEFAULT '{analyst,approver,admin}',  -- who may see it in search
    -- Filled in by PostgreSQL. Title words (A) weigh more than content words (B).
    search_tsv    TSVECTOR GENERATED ALWAYS AS (
                      setweight(to_tsvector('english', title), 'A') ||
                      setweight(to_tsvector('english', content), 'B'))
                  STORED,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_documents_search
    ON knowledge_svc.documents USING GIN (search_tsv);

-- Smaller pieces of each document. Nothing searches this yet; it holds the
-- vector half of hybrid search so semantic search in Sprint 3 needs no new table.
CREATE TABLE IF NOT EXISTS knowledge_svc.chunks (
    id          UUID PRIMARY KEY,
    document_id UUID NOT NULL REFERENCES knowledge_svc.documents(id) ON DELETE CASCADE,  -- same schema: FK is fine
    position    INT NOT NULL,
    content     TEXT NOT NULL,
    embedding   vector(16) NOT NULL  -- 16 = today's local embedding; change when a real model is picked
);

CREATE INDEX IF NOT EXISTS idx_chunks_document
    ON knowledge_svc.chunks (document_id);
