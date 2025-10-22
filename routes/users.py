from fastapi import APIRouter
from controllers import user_controller
from models.user_model import User

router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)

@router.get("/", response_model=list[User])
def get_users():
    return user_controller.get_all_users()

@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    return user_controller.get_user_by_id(user_id)
