import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import User

# Load variables from .env file
load_dotenv()

# Get DATABASE_URL string
DATABASE_URL = os.getenv("DATABASE_URL")

# Create "engine" (SQLAlchemy's bridge to PostgreSQL)
engine = create_engine(DATABASE_URL)

with Session(engine) as session:
    users = session.scalars(select(User)).all()
    for user in users:
        print(f"ID: {user.id} | Email: {user.email} | Credits: {user.credits}") 
    


