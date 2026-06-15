from fastapi import APIRouter, Depends
from utils.response import success, error   # ✅ ADD THIS
from utils.auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me")
def get_me(current_user=Depends(get_current_user)):

    
    return success(
        message="User registered successfully",
        data=current_user
    )