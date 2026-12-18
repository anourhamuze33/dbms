from dbms.comptes.service import CompteService
from sqlalchemy.orm import Session
from dbms.comptes.repository import CompteRepository
from dbms.comptes.schemas import CompteResponse, CreateCompte

class CompteServiceImpl(CompteService):

    def __init__(self, db: Session, repository: CompteRepository):
        self.db = db
        self.repository = repository

    def create(self, data: CreateCompte):

    # def delete(self, user_id):
    # def listAll(self):
    # def get(self, user_id):
