# Cadastro, listagem, atualização e exclusão de clientes.

from dados import clientes, gerar_id
from utils import linha, pausar, ler_texto, ler_inteiro, confirmar


def buscar_cliente(id_cliente):
    for cliente in clientes:
        if cliente["id"] == id_cliente:
            return cliente
    return None


def ler_cpf():
    """Lê um CPF com 11 dígitos (aceita pontos e traço)."""
    while True:
        cpf = input("CPF: ").replace(".", "").replace("-", "").strip()
        if len(cpf) == 11 and cpf.isdigit():
            return cpf
        print("Erro: o CPF deve ter 11 números.")


def cpf_ja_existe(cpf):
    for cliente in clientes:
        if cliente["cpf"] == cpf:
            return True
    return False


def ler_telefone(mensagem):
    """Lê um telefone com DDD: 10 ou 11 números (aceita parênteses, traço e espaço)."""
    while True:
        telefone = input(mensagem)
        for simbolo in "()- ":
            telefone = telefone.replace(simbolo, "")
        if telefone.isdigit() and len(telefone) in (10, 11):
            return telefone
        print("Erro: o telefone deve ter 10 ou 11 números (com DDD).")


def cadastrar_cliente():
    print("\n--- CADASTRAR CLIENTE ---")

    nome = ler_texto("Nome do cliente: ")
    cpf = ler_cpf()
    if cpf_ja_existe(cpf):
        print("Erro: já existe um cliente com esse CPF.")
        return
    telefone = ler_telefone("Telefone: ")

    cliente = {
        "id": gerar_id("cliente"),
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
    }
    clientes.append(cliente)
    print(f"Cliente cadastrado com sucesso! ID: {cliente['id']}")


def listar_clientes():
    print("\n--- LISTA DE CLIENTES ---")
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    print(f"{'ID':<5}{'NOME':<25}{'CPF':<16}{'TELEFONE':<15}")
    for cliente in clientes:
        print(f"{cliente['id']:<5}{cliente['nome'][:24]:<25}"
              f"{formatar_cpf(cliente['cpf']):<16}{formatar_telefone(cliente['telefone']):<15}")


def formatar_cpf(cpf):
    """Ex: 12345678901 -> 123.456.789-01"""
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


def formatar_telefone(telefone):
    """Ex: 83999991234 -> (83) 99999-1234 | 8332221111 -> (83) 3222-1111"""
    return f"({telefone[:2]}) {telefone[2:-4]}-{telefone[-4:]}"


def consultar_cliente():
    print("\n--- CONSULTAR CLIENTE ---")
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    print("1 - Buscar por ID")
    print("2 - Buscar por CPF")
    print("3 - Buscar por nome")
    opcao = input("Opção: ").strip()

    encontrados = []
    if opcao == "1":
        cliente = buscar_cliente(ler_inteiro("ID do cliente: ", 1))
        if cliente is not None:
            encontrados.append(cliente)
    elif opcao == "2":
        cpf = ler_cpf()
        for cliente in clientes:
            if cliente["cpf"] == cpf:
                encontrados.append(cliente)
    elif opcao == "3":
        trecho = ler_texto("Digite o nome (ou parte dele): ").lower()
        for cliente in clientes:
            if trecho in cliente["nome"].lower():
                encontrados.append(cliente)
    else:
        print("Opção inválida.")
        return

    if len(encontrados) == 0:
        print("Nenhum cliente encontrado.")
        return

    for cliente in encontrados:
        print()
        print(f"ID:       {cliente['id']}")
        print(f"Nome:     {cliente['nome']}")
        print(f"CPF:      {formatar_cpf(cliente['cpf'])}")
        print(f"Telefone: {formatar_telefone(cliente['telefone'])}")


def atualizar_cliente():
    print("\n--- ATUALIZAR CLIENTE ---")
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    listar_clientes()
    id_cliente = ler_inteiro("\nDigite o ID do cliente: ", 1)
    cliente = buscar_cliente(id_cliente)
    if cliente is None:
        print("Erro: cliente não encontrado.")
        return

    print("\nO que deseja alterar?")
    print("1 - Nome")
    print("2 - Telefone")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        cliente["nome"] = ler_texto("Novo nome: ")
    elif opcao == "2":
        cliente["telefone"] = ler_telefone("Novo telefone: ")
    else:
        print("Opção inválida.")
        return

    print("Cliente atualizado com sucesso!")


def excluir_cliente():
    print("\n--- EXCLUIR CLIENTE ---")
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    listar_clientes()
    id_cliente = ler_inteiro("\nDigite o ID do cliente: ", 1)
    cliente = buscar_cliente(id_cliente)
    if cliente is None:
        print("Erro: cliente não encontrado.")
        return

    if confirmar(f"Deseja realmente excluir '{cliente['nome']}'?"):
        clientes.remove(cliente)
        print("Cliente excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


def menu_clientes():
    while True:
        print()
        linha()
        print("GERENCIAR CLIENTES")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Consultar cliente")
        print("4 - Atualizar cliente")
        print("5 - Excluir cliente")
        print("0 - Voltar")
        linha()
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            consultar_cliente()
        elif opcao == "4":
            atualizar_cliente()
        elif opcao == "5":
            excluir_cliente()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
        pausar()
