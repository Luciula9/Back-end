from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Consulta(Base):
    __tablename__ = "consultas"

    id_consulta = Column(Integer, primary_key=True, index=True)
    data_consulta = Column(DateTime, nullable=False)
    status = Column(String(20), nullable=False)
    observacoes = Column(String(255))

    id_paciente = Column(Integer, ForeignKey("pacientes.id_paciente"))
    id_profissional = Column(Integer, ForeignKey("profissionais_saude.id_profissional"))
