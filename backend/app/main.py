from fastapi import FastAPI
from sqlalchemy import create_engine, text
from app.config import settings

engine = create_engine(settings.DATABASE_URL)
app = FastAPI(title="Микрозаймы API")


@app.get("/health")
def health_check():

    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar()
    return {"status": "ok", "db_response": result}

