-- BEGIN;

-- -- Step 1: Log a prediction for Bob's spam-detector (model_id = 3) — this succeeds temporarily
-- INSERT INTO inference_logs (model_id, input_text, prediction, confidence)
-- VALUES (3, 'Transaction test for Bob', 'ham', 0.88);

-- -- Step 2: Charge Bob 5 credits — this FAILS because 1 - 5 = -4 violates CHECK (credits >= 0)
-- UPDATE users SET credits = credits - 5 WHERE id = 2;

-- ROLLBACK; 

-- BEGIN;

-- INSERT INTO inference_logs (model_id, input_text, prediction, confidence)
-- VALUES (1, 'Transaction test for Alice', 'positive', 0.94);

-- UPDATE users SET credits = credits - 5 WHERE id = 1;

-- COMMIT;

SELECT email, credits FROM users WHERE id = 1;