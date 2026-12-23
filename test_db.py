import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import User, Model, InferenceLog

# Load variables from .env file
load_dotenv()

# Get DATABASE_URL string
DATABASE_URL = os.getenv("DATABASE_URL")

# Create "engine" (SQLAlchemy's bridge to PostgreSQL)
engine = create_engine(DATABASE_URL)

with Session(engine) as session:
    new_log = InferenceLog(
        model_id=1,
        input_text="Inserted from Python",
        prediction="positive",
        confidence="0,99",
    )

    session.add(new_log)

    alice = session.get(User, 1)
    alice.credits -= 5 

    session.commit() 

    print(f"Saved log ID: {new_log.id} | Alice's new credits: {alice.credits}")

