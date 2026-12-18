from passlib.context import CryptContext
from dbms.core.config import settings

context = CryptContext(schemes=["bcrypt"],  deprecated="auto")

def get_password_hash(password:str):
    return context.hash(password)