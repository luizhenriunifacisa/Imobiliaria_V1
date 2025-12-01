from fastapi import FastAPI
from app.rotas.imovel_rotas import router as imoveis_router
from app.rotas.contratos_rotas import router as contratos_router

app = FastAPI()

app.include_router(imoveis_router)
app.include_router(contratos_router)

@app.get("/")
def home():
    return {"status": "Backend funcionando"}
