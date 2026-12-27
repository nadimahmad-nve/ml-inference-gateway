import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, selectinload, joinedload
from models import User, Model, InferenceLog

# Load variables from .env file
load_dotenv()

# Get DATABASE_URL string
DATABASE_URL = os.getenv("DATABASE_URL")

# Create "engine" (SQLAlchemy's bridge to PostgreSQL)
engine = create_engine(DATABASE_URL, echo=True)

with Session(engine) as session:
    models = session.scalars(select(Model).options(joinedload(Model.owner))).all()

    for model in models:
        print(f"{model.name} owned by {model.owner.email}")
    
