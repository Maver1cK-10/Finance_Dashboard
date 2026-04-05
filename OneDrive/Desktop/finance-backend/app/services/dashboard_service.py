from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.transaction import Transaction


def get_summary(db: Session):
    total_income = db.query(func.sum(Transaction.amount)).filter(
        Transaction.type == "income"
    ).scalar() or 0

    total_expenses = db.query(func.sum(Transaction.amount)).filter(
        Transaction.type == "expense"
    ).scalar() or 0

    net_balance = total_income - total_expenses

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_balance": net_balance
    }


def get_category_totals(db: Session):
    results = db.query(
        Transaction.category,
        Transaction.type,
        func.sum(Transaction.amount).label("total")
    ).group_by(Transaction.category, Transaction.type).all()

    return [
        {"category": r.category, "type": r.type, "total": r.total}
        for r in results
    ]


def get_recent_transactions(db: Session, limit: int = 5):
    results = db.query(Transaction).order_by(
        Transaction.date.desc()
    ).limit(limit).all()

    return results


def get_monthly_trends(db: Session):
    results = db.query(
        func.year(Transaction.date).label("year"),
        func.month(Transaction.date).label("month"),
        Transaction.type,
        func.sum(Transaction.amount).label("total")
    ).group_by(
        func.year(Transaction.date),
        func.month(Transaction.date),
        Transaction.type
    ).order_by(
        func.year(Transaction.date).desc(),
        func.month(Transaction.date).desc()
    ).all()

    return [
        {"year": r.year, "month": r.month, "type": r.type, "total": r.total}
        for r in results
    ]