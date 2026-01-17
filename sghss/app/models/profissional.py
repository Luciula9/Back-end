from sqlalchemy import Column, Integer, String
from app.database import Base

class ProfissionalSaude(Base):
    __tablename__ = "profissionais_saude"

    id_profissional = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    especialidade = Column(String(100))
    crm = Column(String(50))
    telefone = Column(String(20))
    email = Column(String(100))
