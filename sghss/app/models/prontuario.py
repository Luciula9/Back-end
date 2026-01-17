from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Prontuario(Base):
    __tablename__ = "prontuarios"

    id_prontuario = Column(Integer, primary_key=True, index=True)
    descricao = Column(String(500), nullable=False)
    data_registro = Column(DateTime, default=datetime.utcnow)

    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente"))
    id_profissional = Column(Integer, ForeignKey("profissionais_saude.id_profissional"))
