SELECT i.prediction, i.confidence, m.name, m.version, u.email 
FROM inference_logs AS i 
INNER JOIN models AS m ON m.id = i.model_id 
INNER JOIN users AS u ON u.id = m.owner_id  
ORDER BY i.confidence DESC; 

SELECT m.name, m.version 
FROM models AS m 
LEFT JOIN inference_logs AS i ON m.id = i.model_id
WHERE i.id IS NULL; 

SELECT m.name,
    m.version,
    COUNT(i.id) AS total_logs,
    COALESCE(AVG(i.confidence), 0) AS avg_confidence
FROM models AS m 
LEFT JOIN inference_logs AS i ON m.id = i.model_id 
GROUP BY m.name, m.version 
HAVING COUNT(i.id) > 1 AND AVG(i.confidence) > 0.85;