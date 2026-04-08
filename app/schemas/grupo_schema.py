from pydantic import BaseModel

class Grupo(BaseModel):
    nome: str
    empresa: str
    num_integrantes: int
    debut: int