from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class LogAcesso(Base):
    __tablename__ = "logs_acesso"

    id_log = Column(Integer, primary_key=True, index=True)
    acao = Column(String(100))
    data_hora = Column(DateTime, default=datetime.utcnow)
    ip_origem = Column(String(50))
    usuario = Column(String(100))
