from app.repositories import grupo_repository

def criar(grupo):
    return grupo_repository.criar_grupo(grupo)

def listar():
    return grupo_repository.listar_grupos()

def buscar(id):
    return grupo_repository.buscar_grupo(id)

def atualizar(id, dados):
    return grupo_repository.atualizar_grupo(id, dados)

def deletar(id):
    return grupo_repository.deletar_grupo(id)