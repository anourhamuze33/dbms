from fastapi import APIRouter, Depends, Query, status
from dbms.users.dependencies import get_user_service
from dbms.users.schemas import UserUpdate, UserCreate, UserResponse
from dbms.users.service import UserService
from dbms.users.dependencies import get_user_service


router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse)
def createUser(data: UserCreate, service: UserService = Depends(get_user_service)):
    return service.create(data)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.get(user_id)
    