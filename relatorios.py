# Relatórios gerados a partir dos dados em memória.

from dados import produtos, clientes, vendas
from utils import linha, pausar, formatar_moeda
from produtos import ESTOQUE_MINIMO


def relatorio_estoque_baixo():
    print(f"\n--- PRODUTOS COM ESTOQUE BAIXO (até {ESTOQUE_MINIMO} unidades) ---")
    baixos = []
    for produto in produtos:
        if produto["quantidade"] <= ESTOQUE_MINIMO:
            baixos.append(produto)

    if len(baixos) == 0:
        print("Nenhum produto com estoque baixo.")
        return

    print(f"{'ID':<5}{'NOME':<25}{'ESTOQUE':>10}")
    for produto in baixos:
        aviso = "  <- SEM ESTOQUE" if produto["quantidade"] == 0 else ""
        print(f"{produto['id']:<5}{produto['nome'][:24]:<25}{produto['quantidade']:>10}{aviso}")


def relatorio_vendas_por_cliente():
    print("\n--- VENDAS POR CLIENTE ---")
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return

    # Agrupa as vendas pelo ID do cliente: {id: {"nome", "compras", "total"}}
    resumo = {}
    for venda in vendas:
        id_cliente = venda["id_cliente"]
        if id_cliente not in resumo:
            resumo[id_cliente] = {"nome": venda["cliente"], "compras": 0, "total": 0}
        resumo[id_cliente]["compras"] += 1
        resumo[id_cliente]["total"] += venda["total"]

    print(f"{'CLIENTE':<25}{'COMPRAS':>10}{'TOTAL GASTO':>16}")
    for dados_cliente in resumo.values():
        print(f"{dados_cliente['nome'][:24]:<25}{dados_cliente['compras']:>10}"
              f"{formatar_moeda(dados_cliente['total']):>16}")


def relatorio_mais_vendidos():
    print("\n--- PRODUTOS MAIS VENDIDOS ---")
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return

    # Soma a quantidade vendida de cada produto: {id: {"nome", "quantidade", "total"}}
    resumo = {}
    for venda in vendas:
        id_produto = venda["id_produto"]
        if id_produto not in resumo:
            resumo[id_produto] = {"nome": venda["produto"], "quantidade": 0, "total": 0}
        resumo[id_produto]["quantidade"] += venda["quantidade"]
        resumo[id_produto]["total"] += venda["total"]

    # Ordena do mais vendido para o menos vendido
    ranking = sorted(resumo.values(), key=lambda item: item["quantidade"], reverse=True)

    print(f"{'#':<4}{'PRODUTO':<25}{'QTD':>6}{'FATURADO':>16}")
    for posicao, item in enumerate(ranking, start=1):
        print(f"{posicao:<4}{item['nome'][:24]:<25}{item['quantidade']:>6}"
              f"{formatar_moeda(item['total']):>16}")


def relatorio_resumo_geral():
    print("\n--- RESUMO GERAL DA LOJA ---")
    valor_em_estoque = 0
    unidades_em_estoque = 0
    for produto in produtos:
        valor_em_estoque += produto["preco"] * produto["quantidade"]
        unidades_em_estoque += produto["quantidade"]

    faturamento = 0
    for venda in vendas:
        faturamento += venda["total"]

    print(f"Produtos cadastrados:  {len(produtos)}")
    print(f"Unidades em estoque:   {unidades_em_estoque}")
    print(f"Valor do estoque:      {formatar_moeda(valor_em_estoque)}")
    print(f"Clientes cadastrados:  {len(clientes)}")
    print(f"Vendas realizadas:     {len(vendas)}")
    print(f"Faturamento total:     {formatar_moeda(faturamento)}")
    if len(vendas) > 0:
        print(f"Ticket médio:          {formatar_moeda(faturamento / len(vendas))}")


def menu_relatorios():
    while True:
        print()
        linha()
        print("RELATÓRIOS")
        print("1 - Produtos com estoque baixo")
        print("2 - Vendas por cliente")
        print("3 - Produtos mais vendidos")
        print("4 - Resumo geral")
        print("0 - Voltar")
        linha()
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            relatorio_estoque_baixo()
        elif opcao == "2":
            relatorio_vendas_por_cliente()
        elif opcao == "3":
            relatorio_mais_vendidos()
        elif opcao == "4":
            relatorio_resumo_geral()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
        pausar()
