from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


# ---------- User ----------

class UserBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=150)
    phone: str = Field(..., min_length=5, max_length=20)


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=1, max_length=150)
    phone: Optional[str] = Field(None, min_length=5, max_length=20)
    credit_score: Optional[int] = Field(None, ge=0, le=1000)


class UserOut(UserBase):
    id: int
    credit_score: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ---------- Loan ----------

LoanStatus = Literal["pending", "approved", "rejected", "active", "paid"]


class LoanBase(BaseModel):
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    interest_rate: Decimal = Field(..., ge=0, max_digits=5, decimal_places=2)
    term_days: int = Field(..., gt=0)


class LoanCreate(LoanBase):
    user_id: int


class LoanStatusUpdate(BaseModel):
    status: LoanStatus


class LoanOut(LoanBase):
    id: int
    user_id: int
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ---------- Payment ----------

class PaymentCreate(BaseModel):
    loan_id: int
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)


class PaymentOut(BaseModel):
    id: int
    loan_id: int
    amount: Decimal
    paid_at: datetime

    model_config = ConfigDict(from_attributes=True)