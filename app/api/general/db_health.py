from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.core.db import get_db

router = APIRouter()

@router.get('/health/db', status_code=status.HTTP_200_OK)
def db_health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "message": "Connected to Aiven MySQL and it is Live!"
        }
    except SQLAlchemyError as exc:
        print("Database error:", repr(exc))
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )