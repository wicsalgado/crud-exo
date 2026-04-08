from app.database import grupos_collection
from bson import ObjectId

def criar_grupo(grupo):
    result = grupos_collection.insert_one(grupo)
    return {"id": str(result.inserted_id)}

def listar_grupos():
    grupos = []
    for grupo in grupos_collection.find():
        grupo["_id"] = str(grupo["_id"])
        grupos.append(grupo)
    return grupos

def buscar_grupo(id):
    grupo = grupos_collection.find_one({"_id": ObjectId(id)})
    if grupo:
        grupo["_id"] = str(grupo["_id"])
    return grupo

def atualizar_grupo(id, dados):
    grupos_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": dados}
    )
    return buscar_grupo(id)

def deletar_grupo(id):
    result = grupos_collection.delete_one({"_id": ObjectId(id)})
    
    if result.deleted_count == 0:
        return {"error": "Grupo não encontrado"}
    
    return {"message": "Grupo deletado com sucesso"}