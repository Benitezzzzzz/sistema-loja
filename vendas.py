# Registro e listagem de vendas.

from dados import vendas, produtos, clientes, gerar_id
from utils import linha, pausar, ler_inteiro, confirmar, formatar_moeda
from produtos import buscar_produto, listar_produtos
from clientes import buscar_cliente, listar_clientes


def registrar_venda():
    print("\n--- REGISTRAR VENDA ---")
    if len(clientes) == 0:
        print("Erro: cadastre um cliente antes de registrar uma venda.")
        return
    if len(produtos) == 0:
        print("Erro: cadastre um produto antes de registrar uma venda.")
        return

    # 1. Escolher o cliente
    listar_clientes()
    cliente = buscar_cliente(ler_inteiro("\nID do cliente: ", 1))
    if cliente is None:
        print("Erro: cliente não encontrado.")
        return

    # 2. Escolher o produto
    listar_produtos()
    produto = buscar_produto(ler_inteiro("\nID do produto: ", 1))
    if produto is None:
        print("Erro: produto não encontrado.")
        return
    if produto["quantidade"] == 0:
        print("Erro: produto sem estoque.")
        return

    # 3. Informar a quantidade (não pode passar do estoque)
    while True:
        quantidade = ler_inteiro("Quantidade vendida: ", 1)
        if quantidade <= produto["quantidade"]:
            break
        print(f"Erro: estoque insuficiente. Disponível: {produto['quantidade']}")

    # 4. Calcular o total
    total = quantidade * produto["preco"]

    print("\nResumo da venda:")
    print(f"Cliente:        {cliente['nome']}")
    print(f"Produto:        {produto['nome']}")
    print(f"Quantidade:     {quantidade}")
    print(f"Preço unitário: {formatar_moeda(produto['preco'])}")
    print(f"TOTAL:          {formatar_moeda(total)}")

    if not confirmar("\nConfirmar venda?"):
        print("Venda cancelada.")
        return

    # 5. Atualizar o estoque e guardar a venda
    produto["quantidade"] -= quantidade
    venda = {
        "id": gerar_id("venda"),
        "id_cliente": cliente["id"],
        "cliente": cliente["nome"],
        "id_produto": produto["id"],
        "produto": produto["nome"],
        "quantidade": quantidade,
        "preco_unitario": produto["preco"],
        "total": total,
    }
    vendas.append(venda)
    print(f"Venda registrada com sucesso! Estoque restante de "
          f"{produto['nome']}: {produto['quantidade']}")


def listar_vendas():
    print("\n--- VENDAS REALIZADAS ---")
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return

    total_geral = 0
    print(f"{'ID':<5}{'CLIENTE':<20}{'PRODUTO':<20}{'QTD':>5}{'TOTAL':>14}")
    for venda in vendas:
        print(f"{venda['id']:<5}{venda['cliente'][:19]:<20}{venda['produto'][:19]:<20}"
              f"{venda['quantidade']:>5}{formatar_moeda(venda['total']):>14}")
        total_geral += venda["total"]
    print(f"\nTotal vendido: {formatar_moeda(total_geral)}")


def menu_vendas():
    while True:
        print()
        linha()
        print("VENDAS")
        print("1 - Registrar venda")
        print("2 - Listar vendas")
        print("0 - Voltar")
        linha()
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            registrar_venda()
        elif opcao == "2":
            listar_vendas()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
        pausar()
