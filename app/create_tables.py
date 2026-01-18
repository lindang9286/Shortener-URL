# run this file to create the tables in the database once
from .db import Base, engine
from .model import URL

if __name__ == "__main__": 
    print("Creating tables...")
    Base.metadata.create_all(engine)
    print("**********Done************")