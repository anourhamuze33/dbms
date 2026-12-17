from dbms.users.models import User
from dbms.users.schemas import UserResponse, UserCreate
from dbms.users.models import UserStatus

def to_user(dto: UserCreate)-> User:
    return User(
        **dto.model_dump(),
    )



# def to_user_read(user: User) -> UserRead:
#     return UserRead.model_validate(user)