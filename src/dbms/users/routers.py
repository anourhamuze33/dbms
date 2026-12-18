from fastapi import APIRouter, Depends, Query, status
from dbms.users.dependencies import get_user_service
from dbms.users.schemas import UserUpdate, UserCreate, UserResponse, MessageResponse
from dbms.users.service import UserService
from dbms.users.dependencies import get_user_service


router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse)

def createUser(data: UserCreate, service: UserService = Depends(get_user_service)):
    return service.create(data)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.get(user_id)

@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate, service: UserService = Depends(get_user_service)):
    return service.update(user_id, data)

@router.delete("/{user_id}", response_model=MessageResponse)
def delete_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.deleteUser(user_id)

@router.get("/", response_model=list[UserResponse])
def list_users(service: UserService = Depends(get_user_service)):
    return service.listAll()