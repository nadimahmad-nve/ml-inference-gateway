-- 1. Create 3 users (RETURNING prints the auto-generated IDs Postgres assigns)
INSERT INTO users (email, hashed_password, credits)
VALUES
    ('alice@example.com', 'hash_alice_123', 100),
    ('bob@example.com',   'hash_bob_456',   1),   -- Low credits (for testing ACID transactions later)
    ('charlie@example.com', 'hash_charlie_789', 50) -- Will own 0 models (for LEFT JOIN tests)
RETURNING id, email, credits;

-- 2. Register 4 models linked to Alice (id=1) and Bob (id=2)
INSERT INTO models (owner_id, name, version, is_active)
VALUES
    (1, 'sentiment-classifier', 'v1.0', TRUE),
    (1, 'sentiment-classifier', 'v2.0', TRUE),
    (2, 'spam-detector',        'v1.0', TRUE),
    (2, 'toxicity-filter',      'v0.1', FALSE) -- Will have 0 logs (for LEFT JOIN tests)
RETURNING id, owner_id, name, version;

-- 3. Log 6 predictions across models 1, 2, and 3 (leaving model 4 untouched)
INSERT INTO inference_logs (model_id, input_text, prediction, confidence)
VALUES
    (1, 'This product is amazing!',        'positive', 0.95),
    (1, 'Worst delivery experience ever.', 'negative', 0.89),
    (1, 'It works fine, nothing special.', 'neutral',  0.62),
    (2, 'This product is amazing!',        'positive', 0.98),
    (2, 'Absolutely love the build quality', 'positive', 0.91),
    (3, 'CONGRATS! Click here to claim £1000', 'spam', 0.99)
RETURNING id, model_id, prediction, confidence;