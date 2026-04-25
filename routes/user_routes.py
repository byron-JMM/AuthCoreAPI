from fastapi import APIRouter, HTTPException, Depends
from models.user_model import User
from controllers.user_controller import (
    register_controller,
    login_controller,
    users_controller
)
from utils.dependencies import get_current_user

router = APIRouter(tags=["auth"])


@router.post("/register")
def register(user: User):
    result = register_controller(user)

    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])

    return result


@router.post("/login")
def login(user: User):
    result = login_controller(user)

    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])

    return result


@router.get("/users")
def users(current_user=Depends(get_current_user)):
    return users_controller()