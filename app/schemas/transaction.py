from pydantic import BaseModel
from typing import Optional, List
from datetime import date


class TransactionCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: date
    notes: Optional[str] = None


class TransactionUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    date: Optional[date] = None
    notes: Optional[str] = None


class TransactionResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: Optional[str] = None
    created_by: int
    is_deleted: bool

    class Config:
        from_attributes = True


class PaginatedTransactions(BaseModel):
    total: int
    page: int
    limit: int
    results: List[TransactionResponse]