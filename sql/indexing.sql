-- INSERT INTO inference_logs (model_id, input_text, prediction, confidence, created_at)
-- SELECT
--     (floor(random() * 3) + 1)::int,                         -- random model_id: 1, 2, or 3
--     'synthetic payload ' || g,                              -- unique text per row
--     CASE WHEN g % 2 = 0 THEN 'positive' ELSE 'negative' END,
--     round(random()::numeric, 3),                            -- valid confidence between 0 and 1
--     NOW() - (g || ' seconds')::interval                     -- spreads logs across the last ~27 hours
-- FROM generate_series(1, 100000) AS g;

-- EXPLAIN ANALYZE
-- SELECT * FROM inference_logs
-- WHERE created_at >= NOW() - INTERVAL '1 minute';

CREATE INDEX idx_inference_logs_created_at ON inference_logs (created_at);

EXPLAIN ANALYZE
SELECT * FROM inference_logs
WHERE created_at >= NOW() - INTERVAL '1 minute';