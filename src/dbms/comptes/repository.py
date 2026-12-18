from sqlalchemy.orm import Session
from sqlalchemy import select
from dbms.comptes.models import Compte

class CompteRepository():

    def __init__(self, db: Session):
        self.db = db

    def create(self, compte: Compte):
        self.db.add(compte)
        self.db.flush()
        return compte

    def delete(self, compte: Compte):
        self.db.delete()
        self.db.flush()

    def get_by_id(self, compte_id: int):
        compte  = self.db.scalar(select(Compte).where(Compte.id == compte_id))
        return compte
