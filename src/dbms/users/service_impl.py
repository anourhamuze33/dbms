from sqlalchemy.orm import Session
from dbms.users.schemas import UserCreate, UserUpdate
from dbms.users.models import User, UserRole
from dbms.users.repository import UserRepository
from dbms.users.service import UserService
from dbms.users.mapper import to_user

class UserServiceImpl(UserService):

    def __init__(self, db: Session):
        self.db = db
        self.repository = UserRepository(db)

    def create(self, data: UserCreate)->User:
        try:
            user_exist = self.repository.by_email(data.email)
            if user_exist:
                raise ValueError("email exists")
            
            user = to_user(data)


            self.repository.add(user)
            self.db.commit()
            return user
        except Exception:
            self.db.rollback()
            raise

    def getUser(self, user_id:int)->User:
        user = self.repository.get(user_id)

        if user is None:
            raise ValueError("User not found")
        return user

    def getAll(self):
        users = self.repository.all_list()
        return users

    def deleteUser(self, user_id: int):
        try:
            user = self.repository.get(user_id)
            self.repository.delete(user)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise