# backend/app/routes/routes_users.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import UserCreate
from app import models

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/create")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    user = models.User(name=payload.name, shop_name=payload.shop_name, contact=payload.contact)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"status": "ok", "user": {"id": user.id, "name": user.name}}
