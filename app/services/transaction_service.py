from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate
from fastapi import HTTPException, status
from datetime import date
from typing import Optional


def create_transaction(db: Session, data: TransactionCreate, user_id: int):
    if data.type not in ["income", "expense"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Type must be either 'income' or 'expense'"
        )
    transaction = Transaction(**data.model_dump(), created_by=user_id)
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_transactions(
    db: Session,
    user_id: int,
    role: str,
    type: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    page: int = 1,
    limit: int = 10
):
    if role in ["admin", "analyst"]:
        query = db.query(Transaction).filter(Transaction.is_deleted == False)
    else:
        query = db.query(Transaction).filter(
            Transaction.created_by == user_id,
            Transaction.is_deleted == False
        )

    if type:
        query = query.filter(Transaction.type == type)
    if category:
        query = query.filter(Transaction.category == category)
    if start_date:
        query = query.filter(Transaction.date >= start_date)
    if end_date:
        query = query.filter(Transaction.date <= end_date)

    total = query.count()
    results = query.order_by(Transaction.date.desc()).offset((page - 1) * limit).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "results": results
    }


def get_transaction_by_id(db: Session, transaction_id: int):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id,
        Transaction.is_deleted == False
    ).first()
    if not transaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )
    return transaction


def update_transaction(db: Session, transaction_id: int, data: TransactionUpdate, user_id: int, role: str):
    transaction = get_transaction_by_id(db, transaction_id)

    if role != "admin" and transaction.created_by != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only edit your own transactions"
        )

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(transaction, field, value)

    db.commit()
    db.refresh(transaction)
    return transaction


def delete_transaction(db: Session, transaction_id: int, user_id: int, role: str):
    transaction = get_transaction_by_id(db, transaction_id)

    if role != "admin" and transaction.created_by != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own transactions"
        )

    # Soft delete — mark as deleted instead of removing from DB
    transaction.is_deleted = True
    db.commit()
    return {"message": "Transaction deleted successfully"}