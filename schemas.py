from pydantic import BaseModel, ConfigDict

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