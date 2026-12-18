from fastapi import FastAPI
from sqlalchemy import create_engine, text
from config import settings
from schemas import *

engine = create_engine(settings.DATABASE_URL)
app = FastAPI(title="Микрозаймы API")


@app.get("/health")
def health_check():

    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar()
    return {"status": "ok", "db_response": result}

@app.post("/clients", response_model=schemas.ClientOut)
def add_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    return crud.create_client(db, client)