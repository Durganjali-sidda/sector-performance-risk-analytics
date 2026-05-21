from sqlalchemy import create_engine

DB_URL = "postgresql://username:password@localhost:5432/database_name"

engine = create_engine(DB_URL)