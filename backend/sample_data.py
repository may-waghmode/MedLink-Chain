# backend/sample_data.py
from app.database import SessionLocal
from app import models

def add_sample():
    db = SessionLocal()
    items = [
        models.Inventory(name="Dolo 650", brand="Micro Labs", batch="B123", quantity=120, unit="tablets"),
        models.Inventory(name="Crocin", brand="Glaxo", batch="C321", quantity=200, unit="tablets"),
        models.Inventory(name="Azithromycin 500", brand="Cipla", batch="A500", quantity=50, unit="tablets"),
    ]
    for it in items:
        db.add(it)
    db.commit()
    db.close()
    print("sample data added")

if __name__ == "__main__":
    add_sample()
