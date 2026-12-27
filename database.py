import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, selectinload, joinedload
from models import User, Model, InferenceLog

# Load variables from .env file
load_dotenv()

# Get DATABASE_URL string
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

def get_db():
    with Session(engine) as session:
        yield session 

