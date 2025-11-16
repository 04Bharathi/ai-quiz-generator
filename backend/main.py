from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from scraper import scrape_wikipedia
from llm_quiz_generator import generate_quiz_from_text
from database import SessionLocal, engine
from models_db import Quiz
import json
import os

# create DB tables
Quiz.metadata.create_all(bind=engine)

app = FastAPI(title="AI Wiki Quiz Generator - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:5173")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLInput(BaseModel):
    url: str

@app.post("/generate_quiz")
def generate_quiz(payload: URLInput):
    db = SessionLocal()
    # If cached, return existing record
    existing = db.query(Quiz).filter(Quiz.url == payload.url).first()
    if existing:
        data = json.loads(existing.full_quiz_data)
        data["id"] = existing.id
        data["url"] = existing.url
        db.close()
        return data
    try:
        scraped = scrape_wikipedia(payload.url)
    except Exception as e:
        db.close()
        raise HTTPException(status_code=400, detail=str(e))
    quiz_json = generate_quiz_from_text(scraped["clean_text"], title_hint=scraped.get("title",""))
    db_item = Quiz(
        url=payload.url,
        title=quiz_json.get("title", scraped.get("title","")),
        scraped_content=scraped.get("clean_text",""),
        raw_html=scraped.get("raw_html",""),
        full_quiz_data=json.dumps(quiz_json)
    )
    db.add(db_item)
    try:
        db.commit()
    except Exception:
        db.rollback()
        # If unique constraint triggered concurrently, fetch existing
        existing = db.query(Quiz).filter(Quiz.url == payload.url).first()
        if existing:
            data = json.loads(existing.full_quiz_data)
            data["id"] = existing.id
            data["url"] = existing.url
            db.close()
            return data
        else:
            raise
    db.refresh(db_item)
    db.close()
    out = json.loads(db_item.full_quiz_data)
    out["id"] = db_item.id
    out["url"] = db_item.url
    return out

@app.get("/history")
def history():
    db = SessionLocal()
    items = db.query(Quiz).order_by(Quiz.date_generated.desc()).all()
    db.close()
    return [{"id": i.id, "url": i.url, "title": i.title, "date_generated": i.date_generated.isoformat()} for i in items]

@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int):
    db = SessionLocal()
    item = db.query(Quiz).filter(Quiz.id==quiz_id).first()
    db.close()
    if not item:
        raise HTTPException(status_code=404, detail="Quiz not found")
    data = json.loads(item.full_quiz_data)
    data["id"] = item.id
    data["url"] = item.url
    data["raw_html"] = item.raw_html
    return data
