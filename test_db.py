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
    users = session.scalars(select(User).options(selectinload(User.models))).all()

    for user in users:
        print(f"{user.email} : {[m.name for m in user.models]}")
