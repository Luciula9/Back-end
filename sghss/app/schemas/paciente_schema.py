from pydantic import BaseModel
from datetime import date
from typing import Optional

class PacienteCreate(BaseModel):
    nome: str
    cpf: str
    data_nascimento: date
    telefone: Optional[str] = None
    email: Optional[str] = None
    endereco: Optional[str] = None

class PacienteResponse(BaseModel):
    id_paciente: int
    nome: str
    cpf: str

    class Config:
        orm_mode = True
