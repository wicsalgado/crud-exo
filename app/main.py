from fastapi import FastAPI
from app.routers.grupo_router import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"Message": "API EXO funcionando"}