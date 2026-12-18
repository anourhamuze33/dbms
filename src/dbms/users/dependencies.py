from fastapi import Depends
from sqlalchemy.orm import Session
from dbms.core.database import get_db
from dbms.users.repository import UserRepository
from dbms.users.service_impl import UserServiceImpl

def get_user_service(db: Session = Depends(get_db)):
    repository = UserRepository(db)
    return UserServiceImpl(db, repository)
