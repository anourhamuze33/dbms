from dbms.users.models import User
from dbms.users.schemas import UserResponse, UserCreate, UserUpdate
from dbms.users.models import UserStatus

def to_user(dto: UserCreate, hashed_password: str)-> User:
    return User(**dto.model_dump(exclude={"password"}), hashed_password=hashed_password, statut=UserStatus.ACTIF)

def UpdateUser(user: User, dto: UserUpdate):
    up_data = dto.model_dump(exclude_unset=True)
    for field, value in up_data.items():
        if value is not None:
            setattr(user, field, value)
    return user

# def to_user_read(user: User) -> UserResponse:
#     return UserRead.model_validate(user)