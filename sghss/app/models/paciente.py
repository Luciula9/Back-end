from sqlalchemy import Column, Integer, String, Date, DateTime
from datetime import datetime
from app.database import Base

class Paciente(Base):
    __tablename__ = "pacientes"

    id_paciente = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    data_nascimento = Column(Date, nullable=False)
    telefone = Column(String(20))
    email = Column(String(100))
    endereco = Column(String(255))
    data_cadastro = Column(DateTime, default=datetime.utcnow)
