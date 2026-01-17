from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.paciente import Paciente
from app.schemas.paciente_schema import PacienteCreate, PacienteResponse
from app.security.dependencias import obter_usuario_logado

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PacienteResponse)
def criar_paciente(paciente: PacienteCreate, db: Session = Depends(get_db)):
    paciente_existente = db.query(Paciente).filter(Paciente.cpf == paciente.cpf).first()
    if paciente_existente:
        raise HTTPException(status_code=400, detail="CPF já cadastrado")

    novo_paciente = Paciente(**paciente.dict())
    db.add(novo_paciente)
    db.commit()
    db.refresh(novo_paciente)
    return novo_paciente


@router.get("/", response_model=list[PacienteResponse])
def listar_pacientes(db: Session = Depends(get_db)):
    return db.query(Paciente).all()


@router.put("/{id_paciente}", response_model=PacienteResponse)
def atualizar_paciente(
    id_paciente: int,
    paciente: PacienteCreate,
    db: Session = Depends(get_db)
):
    paciente_db = db.query(Paciente).filter(
        Paciente.id_paciente == id_paciente
    ).first()

    if not paciente_db:
        raise HTTPException(status_code=404, detail="Paciente não encontrado")

    for campo, valor in paciente.dict().items():
        setattr(paciente_db, campo, valor)

    db.commit()
    db.refresh(paciente_db)
    return paciente_db

@router.post("/", response_model=PacienteResponse)
def criar_paciente(
    paciente: PacienteCreate,
    usuario=Depends(obter_usuario_logado),
    db: Session = Depends(get_db)
):
    if usuario["perfil"] != "ADMIN":
        raise HTTPException(status_code=403, detail="Acesso negado")

    paciente_existente = db.query(Paciente).filter(Paciente.cpf == paciente.cpf).first()
    if paciente_existente:
        raise HTTPException(status_code=400, detail="CPF já cadastrado")

    novo_paciente = Paciente(**paciente.dict())
    db.add(novo_paciente)
    db.commit()
    db.refresh(novo_paciente)
    return novo_paciente

@router.get("/", response_model=list[PacienteResponse])
def listar_pacientes(
    usuario=Depends(obter_usuario_logado),
    db: Session = Depends(get_db)
):
    return db.query(Paciente).all()
