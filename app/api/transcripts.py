from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Transcript
from app.services.transcription_service import transcribe

router = APIRouter()

@router.post("/transcribe/{call_id}")
def transcribe_call(call_id: int, db: Session = Depends(SessionLocal)):
    text = transcribe("dummy.wav")
    t = Transcript(call_id=call_id, transcript=text)
    db.add(t)
    db.commit()
    return {"call_id": call_id, "transcript": text}
