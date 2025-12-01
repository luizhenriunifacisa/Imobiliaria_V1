from fastapi import APIRouter, HTTPException
from app.repositorio.contrato_repo import ContratoRepository

router = APIRouter(prefix="/contratos")

@router.post("/")
def criar(data: dict):
    return ContratoRepository.create(data)

@router.get("/")
def listar():
    return ContratoRepository.get_all()

@router.get("/{id_contrato}")
def obter(id_contrato: int):
    result = ContratoRepository.get_by_id(id_contrato)
    if not result:
        raise HTTPException(404, "Contrato não encontrado")
    return result

@router.put("/{id_contrato}")
def atualizar(id_contrato: int, data: dict):
    return ContratoRepository.update(id_contrato, data)

@router.delete("/{id_contrato}")
def deletar(id_contrato: int):
    return ContratoRepository.delete(id_contrato)

# -------- PROCEDURE --------
@router.post("/{id_contrato}/encerrar")
def encerrar(id_contrato: int):
    return ContratoRepository.encerrar_contrato(id_contrato)

# -------- FUNÇÃO --------
@router.get("/ativos/qtd")
def qtd_ativos():
    return ContratoRepository.qtd_contratos_ativos()
