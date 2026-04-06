from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from app.db.database import get_db
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse, PaginatedTransactions
from app.services.transaction_service import (
    create_transaction, get_transactions,
    get_transaction_by_id, update_transaction, delete_transaction
)
from app.api.dependencies import get_current_user, require_role
from app.models.user import User

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/", response_model=TransactionResponse)
def create(
    data: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return create_transaction(db, data, current_user.id)


@router.get("/", response_model=PaginatedTransactions)
def list_transactions(
    type: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_transactions(
        db, current_user.id, current_user.role,
        type, category, start_date, end_date, page, limit
    )


@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_one(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_transaction_by_id(db, transaction_id)


@router.put("/{transaction_id}", response_model=TransactionResponse)
def update(
    transaction_id: int,
    data: TransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return update_transaction(db, transaction_id, data, current_user.id, current_user.role)


@router.delete("/{transaction_id}")
def delete(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    return delete_transaction(db, transaction_id, current_user.id, current_user.role)