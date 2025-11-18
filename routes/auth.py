from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from datetime import datetime, timedelta, timezone
import secrets

from database import get_db
from models import User
from schemas import RequestPasswordReset, ResetPassword
from config import settings
from email_utils import send_reset_email
from security import hash_password

router = APIRouter()


@router.post("/request-password-reset", status_code=status.HTTP_202_ACCEPTED)
async def request_password_reset(payload: RequestPasswordReset, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.email == payload.email)
    result = await db.execute(stmt)
    user = result.scalars().first()

    # Do not reveal whether the email exists — respond 202 either way
    if user:
        token = secrets.token_urlsafe(32)
        expiry = datetime.now(timezone.utc) + timedelta(minutes=settings.token_expiry_minutes)

        # Save token and expiry
        user.reset_token = token
        user.reset_token_expiry = expiry
        db.add(user)
        await db.commit()

        reset_link = f"{settings.frontend_url}/reset-password?token={token}"
        # Send email (synchronous). Consider running in background task in production.
        send_reset_email(user.email, reset_link)

    return {"message": "If an account with that email exists, a reset link has been sent."}


@router.post("/reset-password")
async def reset_password(payload: ResetPassword, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.reset_token == payload.token)
    result = await db.execute(stmt)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    now = datetime.now(timezone.utc)
    if not user.reset_token_expiry or user.reset_token_expiry < now:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    # Hash and set new password, clear token fields
    user.password = hash_password(payload.new_password)
    user.reset_token = None
    user.reset_token_expiry = None
    db.add(user)
    await db.commit()

    return {"message": "Password updated successfully"}
