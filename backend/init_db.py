# backend/init_db.py
from app.database import Base, engine
from app import models

def init():
    print("Creating DB tables...")
    Base.metadata.create_all(bind=engine)
    print("Done.")

if __name__ == "__main__":
    init()
