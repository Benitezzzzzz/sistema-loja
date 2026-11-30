# Armazenamento dos dados em memória.
# Os dados ficam apenas enquanto o programa está aberto.

produtos = []   # cada produto: {"id", "nome", "preco", "quantidade"}
clientes = []   # cada cliente: {"id", "nome", "cpf", "telefone"}
vendas = []     # cada venda: {"id", "id_cliente", "cliente", "id_produto", "produto",
                #              "quantidade", "preco_unitario", "total"}

# Próximo ID de cada lista (não reaproveita IDs de itens excluídos)
proximo_id = {
    "produto": 1,
    "cliente": 1,
    "venda": 1,
}


def gerar_id(tipo):
    novo_id = proximo_id[tipo]
    proximo_id[tipo] += 1
    return novo_id
