CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY, 
    email VARCHAR(255) UNIQUE NOT NULL, 
    hashed_password TEXT NOT NULL, 
    credits INTEGER NOT NULL DEFAULT 100 CHECK (credits >= 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW() 
);

CREATE TABLE IF NOT EXISTS models (
    id SERIAL PRIMARY KEY, 
    owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL, 
    version VARCHAR(255) NOT NULL, 
    is_active BOOLEAN NOT NULL DEFAULT True, 
    UNIQUE (owner_id, name, version) 
);

CREATE TABLE IF NOT EXISTS inference_logs (
    id SERIAL PRIMARY KEY, 
    model_id INTEGER NOT NULL REFERENCES models(id) ON DELETE CASCADE,
    input_text TEXT NOT NULL, 
    prediction VARCHAR(255) NOT NULL,
    confidence REAL NOT NULL CHECK (confidence >= 0 AND confidence <= 1),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);