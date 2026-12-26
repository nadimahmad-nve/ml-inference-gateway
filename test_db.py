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
    alice = session.get(User, 1)
    print(f"{alice.email} owns:")
    for m in alice.models:
        print(f"{m.name} ({m.version}) -> {len(m.logs)} logs")