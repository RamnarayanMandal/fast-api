from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db
from schema.user_schema import UserCreate, UserLogin
from services.user_service import UserService
from utils.response import success, error   # ✅ ADD THIS

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    result = UserService.register(db, user)

    if not result:
        return error(
            message="User already exists",
            status_code=400
        )

    return success(
        message="User registered successfully",
        data={
            "id": str(result.id),
            "name": result.name,
            "email": result.email
        }
    )


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    result = UserService.login(db, user)

    if not result:
        return error(
            message="Invalid credentials",
            status_code=401
        )

    return success(
        message="Login successful",
        data=result
    )