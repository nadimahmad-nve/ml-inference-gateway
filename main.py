from fastapi import FastAPI, Depends
from sqlalchemy import select 
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import Model 
from schemas import ModelOut

# Initialise FastAPI 
app = FastAPI()

@app.get("/models", response_model=list[ModelOut])
def get_models(db: Session=Depends(get_db)): 
    return db.scalars(select(Model).options(joinedload(Model.owner))).all() 