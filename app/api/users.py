# app/api/users.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.user import User
from app.schemas.user import UserRead
from app.api.auth import get_current_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserRead])
def list_users(
    db: Session = Depends(get_db),
    token: str = Depends(get_current_user),  # защита (через Authorize)
):
    # token пока не используем, но он обязателен для доступа
    return db.query(User).all()


@router.get("/me")
def me(token: str = Depends(get_current_user)):
    return {"token": token}
