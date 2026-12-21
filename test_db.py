import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, text 

# Load variables from .env file
load_dotenv()

# Get DATABASE_URL string
DATABASE_URL = os.getenv("DATABASE_URL")

# Create "engine" (SQLAlchemy's bridge to PostgreSQL)
engine = create_engine(DATABASE_URL)

with engine.connect() as conn: 
    result = conn.execute(text("SELECT email, credits FROM users;"))

    for row in result:
        print(row)

