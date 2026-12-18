from sqlalchemy.orm import Session
from . import models, schemas

def create_user(db: Session, user: schemas.UserCreate):
    db_client = models.User(**user.model_dump())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client