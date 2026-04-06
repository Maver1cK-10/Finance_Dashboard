from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.dependencies import require_role
from app.models.user import User
from app.services.dashboard_service import (
    get_summary, get_category_totals,
    get_recent_transactions, get_monthly_trends
)
from app.schemas.transaction import TransactionResponse

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary")
def summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return get_summary(db)


@router.get("/by-category")
def by_category(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return get_category_totals(db)


@router.get("/recent", response_model=list[TransactionResponse])
def recent(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return get_recent_transactions(db)


@router.get("/trends")
def trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "analyst"))
):
    return get_monthly_trends(db)