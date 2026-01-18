from fastapi import FastAPI
from app.api import calls, transcripts, analytics
from app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CallSense Platform")
app.include_router(calls.router)
app.include_router(transcripts.router)
app.include_router(analytics.router)
