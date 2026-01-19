# run this file to create the tables in the database once
from .db.base import Base
from .db.session import engine
from .models.urls import URL

if __name__ == "__main__": 
    print("Creating tables...")
    Base.metadata.create_all(engine)
    print("**********Done************")