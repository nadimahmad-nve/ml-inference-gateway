SELECT i.prediction, i.confidence, m.name, m.version, u.email 
FROM inference_logs AS i 
INNER JOIN models AS m ON m.id = i.model_id 
INNER JOIN users AS u ON u.id = m.owner_id  
ORDER BY i.confidence DESC; 