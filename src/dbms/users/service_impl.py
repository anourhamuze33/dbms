from sqlalchemy.orm import Session
from dbms.users.schemas import UserCreate, UserUpdate
from dbms.users.models import User
from dbms.users.repository import UserRepository
from dbms.users.service import UserService
from dbms.users.mapper import to_user, UpdateUser
from dbms.users.exceptions import EmailAlreadyExistsError, UserNotFound, UserBlocked

class UserServiceImpl(UserService):

    def __init__(self, db: Session, repository: UserRepository):
        self.db = db
        self.repository = repository

    def create(self, data: UserCreate)->User:
            
        user_exist = self.repository.by_email(data.email)
        if user_exist:
            raise EmailAlreadyExistsError("email exists")
            
        user = to_user(data)

        try:
            self.repository.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user
        
        except Exception:
            self.db.rollback()
            raise

        # return to_user_response(user)


    def get(self, user_id:int)->User:
        user = self.repository.get(user_id)
        
        if not user:
            raise UserNotFound("Utilisateur introuvable.")
        
        # return user

    def listAll(self):
        users = self.repository.all_list()

        # return users

    def deleteUser(self, user_id: int):
        try:
            user = self.repository.get(user_id)
            self.repository.delete(user)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

    def update(self, user_id: int, data:UserUpdate):
        user = self.repository.get(user_id)
        if not user:
            raise UserNotFound("Utilisateur introuvable.")
        UpdateUser(user, data)
        self.db.commit()
        self.db.refresh(user)