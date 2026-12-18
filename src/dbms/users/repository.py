from sqlalchemy.orm import Session
from dbms.users.models import User
from sqlalchemy import select

class UserRepository():
    def __init__(self, db: Session):
        self.db = db
        
    def get(self, user_id: int):
        user = self.db.get(User, user_id)
        return user
    
    def by_email(self, email: str):
        user_by_email = self.db.scalar(select(User).where(User.email == email))
        return user_by_email
    
    def all_list(self):
        users = list(self.db.scalars(select(User)).all())
        return users

    def add(self, user: User):
        self.db.add(user)
        self.db.flush()
        return user

    def update(self, user: User)->User:
        self.db.flush()
        self.db.refresh(user)
        return user
    def delete(self, user:User):
        self.db.delete(user)
        self.db.flush()


    