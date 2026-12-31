from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select 
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import Model, InferenceLog, User 
from schemas import ModelOut, PredictResponse, PredictRequest
import time 
import random 

# Initialise FastAPI 
app = FastAPI()

# Helper functions
def run_dummy_model(text: str): 
    start = time.perf_counter() 
    time.sleep(0.5)
    prediction = "something"
    confidence = random.uniform(0, 1)
    latency_ms = int((time.perf_counter() - start) * 1000)

    return (prediction, confidence, latency_ms)

@app.get("/models", response_model=list[ModelOut])
def get_models(db: Session=Depends(get_db)): 
    return db.scalars(select(Model).options(joinedload(Model.owner))).all() 

@app.post("/predict", response_model=PredictResponse, status_code=201)
def predict(payload: PredictRequest, db: Session=Depends(get_db)):
    # Getting the relevant rows from the database 
    user = db.get(User, payload.user_id)
    model = db.get(Model, payload.model_id) 

    # Validating the input 
    if user is None:
        raise HTTPException(status_code=404, detail="User is None.")

    if model is None:
            raise HTTPException(status_code=404, detail="Model is None.")

    # Check if model is active
    if not model.is_active: 
        raise HTTPException(status_code=400, detail="Model is inactive.")

    # Check if the user has enough credits
    if user.credits < 1: 
        raise HTTPException(status_code=400, detail="Insufficient Credits.")

    prediction, confidence, latency_ms = run_dummy_model(payload.input_text)

    # Create a new object (analagous to row)
    new_log = InferenceLog(
        model_id = payload.model_id,
        input_text = payload.input_text,
        prediction = prediction,  
        confidence = confidence,
        latency_ms = latency_ms
    ) 

    # Staging the row to be committed to the database, subtracting credits and committing the change
    db.add(new_log)
    user.credits -= 1 
    db.commit() 

    db.refresh(new_log)

    return new_log

    