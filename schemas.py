from pydantic import BaseModel, ConfigDict
from datetime import datetime

class OwnerOut(BaseModel): 
    id: int 
    email: str
    
    model_config = ConfigDict(from_attributes=True)

class ModelOut(BaseModel):
    id: int
    name: str 
    version: str
    is_active: bool 
    owner: OwnerOut 

    model_config = ConfigDict(from_attributes=True)

class PredictRequest(BaseModel): 
    user_id: int 
    model_id: int 
    input_text: str 

class PredictResponse(BaseModel): 
    id: int 
    model_id: int 
    input_text: str
    prediction: str
    confidence: float
    latency_ms: int | None 
    created_at: datetime 

    model_config = ConfigDict(from_attributes=True)