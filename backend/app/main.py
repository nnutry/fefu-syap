from typing import List

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

import crud
import schemas
from database import engine, get_db, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Микрозаймы API")


@app.get("/health")
def health_check():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar()
    return {"status": "ok", "db_response": result}


@app.post("/users", response_model=schemas.UserOut)
def add_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_phone(db, user.phone):
        raise HTTPException(status_code=409, detail="Пользователь с таким телефоном уже есть")
    return crud.create_user(db, user)


@app.post("/loans", response_model=schemas.LoanOut)
def add_loan(loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    if not crud.get_user(db, loan.user_id):
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return crud.create_loan(db, loan)


@app.post("/payments", response_model=schemas.PaymentOut)
def add_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db)):
    if not crud.get_loan(db, payment.loan_id):
        raise HTTPException(status_code=404, detail="Займ не найден")
    return crud.create_payment(db, payment)

@app.get("/users", response_model=List[schemas.UserOut])
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_users(db, skip, limit)

@app.get("/users/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise  HTTPException(status_code=404, detail="Пользователь не найден")
    return user

@app.patch("/users/{user_id}", response_model=schemas.UserOut)
def patch_user(user_id: int, data: schemas.UserUpdate,  db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise  HTTPException(status_code=404, detail="Пользователь не найден")
    if data.phone and data.phone != user.phone:
        if crud.get_user_by_phone(db, user.phone, data.phone):
            raise HTTPException(status_code=409, detail="Этот телифон уже занят")
    return crud.update_user(db, user.phone, data)

@app.delete("/users/{user_id}", status_code=204)
def remove_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    crud.delete_loan(db, user)

@app.get("/loans", response_model=List[schemas.LoanOut])
def list_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_loans(db, skip, limit)

@app.get("/loans/{loan_id}", response_model=schemas.UserOut)
def get_loan(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan(db, loan_id)
    if not loan:
        raise  HTTPException(status_code=404, detail="Займ не найден")
    return loan


@app.delete("/loans/{loan_id}", status_code=204)
def remove_loan(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan(db, loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Займ не найден")
    crud.delete_loan(db, loan)

@app.patch("/loans/{loan_id}", response_model=schemas.UserOut)
def patch_loan(loan_id: int, data: schemas.LoanStatusUpdate,  db: Session = Depends(get_db)):
    loan = crud.get_loan(db, loan_id)
    if not loan:
        raise  HTTPException(status_code=404, detail="Займ не найден")

    return crud.update_loan_status(db, loan, data.status)
