from fastapi import APIRouter
from app.schemas.grupo_schema import Grupo
from app.services import grupo_service

router = APIRouter(prefix="/grupos", tags=["Grupos"])

@router.post("/")
def criar_grupo(grupo: Grupo):
    return grupo_service.criar(grupo.model_dump())

@router.get("/")
def listar_grupos():
    return grupo_service.listar()

@router.get("/{id}")
def buscar_grupo(id: str):
    return grupo_service.buscar(id)

@router.put("/{id}")
def atualizar_grupo(id: str, grupo: Grupo):
    return grupo_service.atualizar(id, grupo.model_dump())

@router.delete("/{id}")
def deletar_grupo(id: str):
    return grupo_service.deletar(id)