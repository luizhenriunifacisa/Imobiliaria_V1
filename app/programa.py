import requests
import json
import os

BASE_URL = "http://127.0.0.1:8000"

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

# ------------------- IMÓVEIS -------------------

def criar_imovel():
    limpar()
    print("=== CADASTRAR IMÓVEL ===")
    data = {
        "endereco": input("Endereço: "),
        "tipo": input("Tipo: "),
        "valor_aluguel": float(input("Valor aluguel: ")),
        "qtd_quartos": int(input("Quantidade de quartos: ")),
        "area": float(input("Área: ")),
        "disponibilidade": "Disponível"
    }

    r = requests.post(f"{BASE_URL}/imoveis/", json=data)
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")


def listar_imoveis():
    limpar()
    print("=== LISTA DE IMÓVEIS ===")

    r = requests.get(f"{BASE_URL}/imoveis/")
    imoveis = r.json()

    if not imoveis:
        print("Nenhum imóvel encontrado.")
        input("\nPressione ENTER para continuar...")
        return

    for imovel in imoveis:
        print(f"\n--- IMÓVEL {imovel['id_imovel']} ---")
        print(f"ID: {imovel['id_imovel']}")
        print(f"Endereço: {imovel['endereco']}")
        print(f"Tipo: {imovel['tipo']}")
        print(f"Valor aluguel: R$ {imovel['valor_aluguel']}")
        print(f"Quartos: {imovel['qtd_quartos']}")
        print(f"Área: {imovel['area']} m²")
        print(f"Disponibilidade: {imovel['disponibilidade']}")
        print("-" * 30)

    input("\nPressione ENTER para continuar...")


def atualizar_imovel():
    limpar()
    print("=== ATUALIZAR IMÓVEL ===")
    id_ = int(input("ID do imóvel: "))

    data = {
        "endereco": input("Novo endereço: "),
        "tipo": input("Novo tipo: "),
        "valor_aluguel": float(input("Novo valor de aluguel: ")),
        "qtd_quartos": int(input("Quantidade de quartos: ")),
        "area": float(input("Nova área: ")),
        "disponibilidade": input("Disponibilidade (Disponível/Alugado/Inativo): ")
    }

    r = requests.put(f"{BASE_URL}/imoveis/{id_}", json=data)
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")

def remover_imovel():
    limpar()
    print("=== REMOVER IMÓVEL ===")
    id_ = int(input("ID do imóvel: "))
    r = requests.delete(f"{BASE_URL}/imoveis/{id_}")
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")

# ------------------- CONTRATOS -------------------

def criar_contrato():
    limpar()
    print("=== CRIAR CONTRATO ===")

    data = {
        "data_inicio": input("Data início (YYYY-MM-DD): "),
        "data_fim": input("Data fim (YYYY-MM-DD): "),
        "valor_mensal": float(input("Valor mensal: ")),
        "dia_vencimento": int(input("Dia vencimento: ")),
        "status": "Ativo",
        "inquilino_cpf": input("CPF do inquilino: "),
        "imovel_id": int(input("ID do imóvel: "))
    }

    r = requests.post(f"{BASE_URL}/contratos/", json=data)
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")

def listar_contratos():
    limpar()
    print("=== LISTA DE CONTRATOS ===")
    r = requests.get(f"{BASE_URL}/contratos/")
    contratos = r.json()

    if not contratos:
        print("Nenhum contrato encontrado.")
        input("\nPressione ENTER para continuar...")
        return

    for contrato in contratos:
        print(f"\n--- CONTRATO {contrato['id_contrato']} ---")
        print(f"ID: {contrato['id_contrato']}")
        print(f"Data início: {contrato['data_inicio']}")
        print(f"Data fim: {contrato['data_fim']}")
        print(f"Valor mensal: R$ {contrato['valor_mensal']}")
        print(f"Dia vencimento: {contrato['dia_vencimento']}")
        print(f"Status: {contrato['status']}")
        print(f"Inquilino CPF: {contrato['inquilino_cpf']}")
        print(f"Imóvel ID: {contrato['imovel_id']}")
        print("-" * 30)

    input("\nPressione ENTER para continuar...")

def encerrar_contrato():
    limpar()
    print("=== ENCERRAR CONTRATO (PROCEDURE) ===")
    id_ = int(input("ID do contrato: "))
    r = requests.post(f"{BASE_URL}/contratos/{id_}/encerrar")
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")

def qtd_contratos_ativos():
    limpar()
    print("=== FUNÇÃO: QUANTIDADE DE CONTRATOS ATIVOS ===")
    r = requests.get(f"{BASE_URL}/contratos/ativos/qtd")
    print("Resultado:", r.json())
    input("\nPressione ENTER para continuar...")

# ------------------- MENU PRINCIPAL -------------------

def menu():
    while True:
        limpar()
        print("=== SISTEMA IMOBILIÁRIA ===")
        print("1. Cadastrar Imóvel")
        print("2. Listar Imóveis")
        print("3. Atualizar Imóvel")
        print("4. Remover Imóvel")
        print("5. Criar Contrato")
        print("6. Listar Contratos")
        print("7. Encerrar Contrato (Procedure)")
        print("8. Ver Contratos Ativos (Função)")
        print("0. Sair")
        opcao = input("\nEscolha: ")

        if opcao == "1":
            criar_imovel()
        elif opcao == "2":
            listar_imoveis()
        elif opcao == "3":
            atualizar_imovel()
        elif opcao == "4":
            remover_imovel()
        elif opcao == "5":
            criar_contrato()
        elif opcao == "6":
            listar_contratos()
        elif opcao == "7":
            encerrar_contrato()
        elif opcao == "8":
            qtd_contratos_ativos()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
            input("\nPressione ENTER...")

if __name__ == "__main__":
    menu()
