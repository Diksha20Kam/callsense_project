from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Analytics, Transcript
from app.services.analytics_service import analyze_text

router = APIRouter()

@router.post("/analyze/{call_id}")
def analyze(call_id: int, db: Session = Depends(SessionLocal)):
    transcript = db.query(Transcript).filter_by(call_id=call_id).first()
    sentiment, summary = analyze_text(transcript.transcript)
    a = Analytics(call_id=call_id, sentiment=sentiment, summary=summary)
    db.add(a)
    db.commit()
    return {"sentiment": sentiment, "summary": summary}
