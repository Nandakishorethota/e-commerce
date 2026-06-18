from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas import UserCreate
from backend import database_models
from backend.security import hash_password
from backend.dependencies import get_current_admin

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    db_user = database_models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password=hash_password(user.password),
        is_admin=False
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.get("/")
def get_users(
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(
        database_models.User
    ).all()


@router.get("/stats")
def get_users_count(
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):

    user_count = db.query(
        database_models.User
    ).count()

    return {
        "users": user_count
    }


@router.get("/{user_id}")
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = (
        db.query(database_models.User)
        .filter(database_models.User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db)
):

    user = db.query(
        database_models.User
    ).filter(
        database_models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted"
    }