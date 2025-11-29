# backend/app/models.py
from sqlalchemy import Column, Integer, String, DateTime, Float, Text
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    shop_name = Column(String, nullable=True)
    contact = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    brand = Column(String, nullable=True)
    batch = Column(String, nullable=True)
    quantity = Column(Integer, default=0)
    unit = Column(String, default="units")
    last_updated = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
    notes = Column(Text, nullable=True)
