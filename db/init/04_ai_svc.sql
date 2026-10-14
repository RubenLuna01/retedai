-- SCRUM-22: one row per AI analysis run.
-- No foreign key to case_svc: the AI service checks the case through GET /cases/{id}.
CREATE SCHEMA IF NOT EXISTS ai_svc;

CREATE TABLE IF NOT EXISTS ai_svc.analyses (
    id UUID PRIMARY KEY,
    case_id UUID NOT NULL,
    requested_by VARCHAR(255) NOT NULL,
    causes JSONB NOT NULL DEFAULT '[]' CHECK (jsonb_typeof(causes) = 'array'),
    recommendations JSONB NOT NULL DEFAULT '[]' CHECK (jsonb_typeof(recommendations) = 'array'),
    sources JSONB NOT NULL DEFAULT '[]' CHECK (jsonb_typeof(sources) = 'array'),
    source_model VARCHAR(128) NOT NULL,
    generated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_analyses_case_id_generated_at
    ON ai_svc.analyses (case_id, generated_at DESC);
