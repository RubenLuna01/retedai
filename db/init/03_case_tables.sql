CREATE TABLE IF NOT EXISTS case_svc.cases (
    id UUID PRIMARY KEY,
    title VARCHAR(160) NOT NULL,
    description VARCHAR(5000) NOT NULL,
    priority VARCHAR(32) NOT NULL,
    status VARCHAR(32) NOT NULL DEFAULT 'open',
    diagnosis TEXT,
    created_by VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS case_svc.case_actions (
    id UUID PRIMARY KEY,
    case_id UUID NOT NULL REFERENCES case_svc.cases(id) ON DELETE CASCADE,
    action VARCHAR(255) NOT NULL,
    actor VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cases_created_at
    ON case_svc.cases (created_at DESC);

CREATE INDEX IF NOT EXISTS idx_case_actions_case_id
    ON case_svc.case_actions (case_id);
-- Safe to reapply to an existing database when upgrading assignment support.
ALTER TABLE case_svc.cases ADD COLUMN IF NOT EXISTS assigned_to VARCHAR(255);
ALTER TABLE case_svc.cases ADD COLUMN IF NOT EXISTS assigned_at TIMESTAMPTZ;
