# Cadastro, listagem, atualização e exclusão de produtos.

from dados import produtos, gerar_id
from utils import linha, pausar, ler_texto, ler_inteiro, ler_decimal, confirmar, formatar_moeda


def buscar_produto(id_produto):
    for produto in produtos:
        if produto["id"] == id_produto:
            return produto
    return None


def nome_ja_existe(nome, id_ignorado=None):
    """Verifica se já existe outro produto com o mesmo nome."""
    for produto in produtos:
        if produto["nome"].lower() == nome.lower() and produto["id"] != id_ignorado:
            return True
    return False


def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")

    nome = ler_texto("Nome do produto: ")
    if nome_ja_existe(nome):
        print("Erro: já existe um produto com esse nome.")
        return

    preco = ler_decimal("Preço (R$): ")
    quantidade = ler_inteiro("Quantidade em estoque: ", 0)

    produto = {
        "id": gerar_id("produto"),
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade,
    }
    produtos.append(produto)
    print(f"Produto cadastrado com sucesso! ID: {produto['id']}")


def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    print(f"{'ID':<5}{'NOME':<25}{'PREÇO':>14}{'ESTOQUE':>10}")
    for produto in produtos:
        print(f"{produto['id']:<5}{produto['nome']:<25}"
              f"{formatar_moeda(produto['preco']):>14}{produto['quantidade']:>10}")


def atualizar_produto():
    print("\n--- ATUALIZAR PRODUTO ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    listar_produtos()
    id_produto = ler_inteiro("\nDigite o ID do produto: ", 1)
    produto = buscar_produto(id_produto)
    if produto is None:
        print("Erro: produto não encontrado.")
        return

    print("\nO que deseja alterar?")
    print("1 - Nome")
    print("2 - Preço")
    print("3 - Quantidade em estoque")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        novo_nome = ler_texto("Novo nome: ")
        if nome_ja_existe(novo_nome, produto["id"]):
            print("Erro: já existe um produto com esse nome.")
            return
        produto["nome"] = novo_nome
    elif opcao == "2":
        produto["preco"] = ler_decimal("Novo preço (R$): ")
    elif opcao == "3":
        produto["quantidade"] = ler_inteiro("Nova quantidade: ", 0)
    else:
        print("Opção inválida.")
        return

    print("Produto atualizado com sucesso!")


def excluir_produto():
    print("\n--- EXCLUIR PRODUTO ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    listar_produtos()
    id_produto = ler_inteiro("\nDigite o ID do produto: ", 1)
    produto = buscar_produto(id_produto)
    if produto is None:
        print("Erro: produto não encontrado.")
        return

    if confirmar(f"Deseja realmente excluir '{produto['nome']}'?"):
        produtos.remove(produto)
        print("Produto excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


def menu_produtos():
    while True:
        print()
        linha()
        print("GERENCIAR PRODUTOS")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Excluir produto")
        print("0 - Voltar")
        linha()
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            atualizar_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
        pausar()
