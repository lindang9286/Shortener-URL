from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
import psycopg2

# Define DB URLpip install python-dotenv
load_dotenv()
DB_URL = os.getenv("DATABASE_URL")
# Create the SQLAlchemy engine
engine = create_engine(DB_URL, echo=False, 
                       pool_size=20,        # số connection giữ sẵn
                       max_overflow=30,     # cho phép vượt pool_size
                       pool_timeout=30,     # timeout chờ connection
                       pool_pre_ping=True, # tránh dead connection
                       )

# Create the session factory
SessionLocal = sessionmaker(bind=engine, autoflush=False)