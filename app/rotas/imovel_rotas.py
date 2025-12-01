from fastapi import APIRouter, HTTPException
from app.repositorio.imovel_repo import ImovelRepository

router = APIRouter(prefix="/imoveis")

@router.post("/")
def criar_imovel(data: dict):
    return ImovelRepository.create_imovel(data)

@router.get("/")
def listar_imoveis():
    return ImovelRepository.get_all()

@router.get("/{id_imovel}")
def obter_imovel(id_imovel: int):
    result = ImovelRepository.get_by_id(id_imovel)
    if not result:
        raise HTTPException(404, "Imóvel não encontrado")
    return result

@router.put("/{id_imovel}")
def atualizar_imovel(id_imovel: int, data: dict):
    return ImovelRepository.update(id_imovel, data)

@router.delete("/{id_imovel}")
def deletar_imovel(id_imovel: int):
    return ImovelRepository.delete(id_imovel)
