# backend/app/routes/routes_chatbot.py
import os
import requests
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import ChatQuery
from app import crud

router = APIRouter(prefix="/chatbot", tags=["chatbot"])

DEEPSEEK_URL = os.environ.get("DEEPSEEK_URL")   # e.g. https://api.deepseek.example/v1/query
DEEPSEEK_KEY = os.environ.get("DEEPSEEK_KEY")   # if your DeepSeek requires a key

@router.post("/query")
def query(payload: ChatQuery, db: Session = Depends(get_db)):
    text = (payload.message or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="Empty message")

    # If deepseek config available, call it
    if DEEPSEEK_URL and DEEPSEEK_KEY:
        try:
            headers = {"Authorization": f"Bearer {DEEPSEEK_KEY}", "Content-Type": "application/json"}
            body = {"query": text, "top_k": 5}
            r = requests.post(DEEPSEEK_URL, json=body, headers=headers, timeout=8)
            r.raise_for_status()
            data = r.json()
            # assume data has 'reply' or 'results'
            reply = data.get("reply") or " ".join([str(x) for x in data.get("results", [])]) or "I found nothing relevant."
            return {"reply": reply, "source": "deepseek"}
        except Exception as e:
            # fallback to local responder if deepseek fails
            pass

    # Local retrieval-based responder (fallback)
    # Search inventory for keywords
    results = crud.get_all_inventory(db)
    lowered = text.lower()
    found = []
    for it in results:
        if it.name and it.name.lower() in lowered:
            found.append({"name": it.name, "quantity": it.quantity, "unit": it.unit})
    if found:
        lines = [f"{f['name']} — {f['quantity']} {f['unit']}" for f in found]
        reply = "I found these in stock:\n" + "\n".join(lines)
        return {"reply": reply, "source": "local-inventory"}

    # Basic Q/A templates
    if any(w in lowered for w in ["stock", "available", "have", "in stock"]):
        total_items = len(results)
        reply = f"I can see {total_items} different items in inventory. Ask me about a specific medicine name."
        return {"reply": reply, "source": "local-template"}

    # Default fallback: echo + suggestion
    reply = f"I didn't find a direct match. I can search inventory or answer simple queries about stock/store. You said: \"{text}\""
    return {"reply": reply, "source": "fallback"}
