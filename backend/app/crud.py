# backend/app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def get_all_inventory(db: Session):
    return db.query(models.Inventory).all()

def get_inventory_by_name(db: Session, name: str):
    return db.query(models.Inventory).filter(models.Inventory.name.ilike(f"%{name}%")).all()

def create_inventory(db: Session, item: schemas.InventoryCreate):
    db_item = models.Inventory(
        name=item.name,
        brand=item.brand,
        batch=item.batch,
        quantity=item.quantity,
        unit=item.unit,
        notes=item.notes
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_inventory_quantity(db: Session, item_id: int, new_qty: int):
    it = db.query(models.Inventory).filter(models.Inventory.id == item_id).first()
    if not it:
        return None
    it.quantity = new_qty
    db.commit()
    db.refresh(it)
    return it
