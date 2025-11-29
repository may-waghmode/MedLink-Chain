# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes import routes_users, routes_inventory, routes_chatbot

app = FastAPI(title="MedLink-Chain Backend")

# Create DB tables if not exists
Base.metadata.create_all(bind=engine)

# CORS - allow local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only; restrict for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ping")
def ping():
    return {"message": "pong from MediLink backend"}

# Include routers
app.include_router(routes_users.router)
app.include_router(routes_inventory.router)
app.include_router(routes_chatbot.router)
