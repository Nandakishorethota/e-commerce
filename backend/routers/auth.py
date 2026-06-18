from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.schemas import LoginRequest

from backend.database import get_db
from backend import database_models
from backend.security import verify_password
from backend.auth_utils import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)



@router.post("/login")
def login(
    user: LoginRequest,
    db: Session = Depends(get_db)
):
    
    db_user = (
        db.query(database_models.User)
        .filter(database_models.User.email == user.email)
        .first()
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if not verify_password(
    user.password,
    db_user.password
  ):
      raise HTTPException(
        status_code=401,
        detail="Invalid password"
    )

    token = create_access_token(
    {
        "user_id": db_user.id,
        "is_admin": db_user.is_admin
    }
  )

    return {
        "access_token": token,
           "is_admin": db_user.is_admin
 }  