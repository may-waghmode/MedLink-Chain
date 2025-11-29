# backend/app/routes/routes_inventory.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/inventory", tags=["inventory"])

@router.get("/all", response_model=List[schemas.InventoryOut])
def get_all_inventory(db: Session = Depends(get_db)):
    return crud.get_all_inventory(db)

@router.post("/add", response_model=schemas.InventoryOut)
def add_inventory(item: schemas.InventoryCreate, db: Session = Depends(get_db)):
    return crud.create_inventory(db, item)

@router.post("/update-qty/{item_id}")
def update_qty(item_id: int, qty_payload: dict, db: Session = Depends(get_db)):
    if "quantity" not in qty_payload:
        raise HTTPException(status_code=400, detail="quantity field missing")
    it = crud.update_inventory_quantity(db, item_id, int(qty_payload["quantity"]))
    if not it:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"status": "ok", "item": {"id": it.id, "quantity": it.quantity}}
