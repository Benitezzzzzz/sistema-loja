# Sistema de Gerenciamento de Loja

Projeto avaliativo da disciplina **Coding** – Curso de Análise e Desenvolvimento de Sistemas (UNINASSAU João Pessoa).

## Integrantes

| Nome | Matrícula |
|------|-----------|
| _preencher_ | _preencher_ |
| _preencher_ | _preencher_ |
| _preencher_ | _preencher_ |

## Descrição

Sistema em Python, executado pelo terminal, para ajudar no gerenciamento de uma pequena loja. Ele permite cadastrar produtos e clientes, consultar o estoque e registrar vendas.

## Objetivos

- Organizar o cadastro de produtos e o controle do estoque.
- Registrar as vendas, calculando o valor total automaticamente.
- Aplicar os conceitos da disciplina: funções, módulos, condicionais, repetições, listas, dicionários e tratamento de erros.

## Funcionalidades

**Produtos**
- Cadastrar (nome, ID automático, preço e quantidade em estoque)
- Listar (ID, nome, preço e quantidade disponível)
- Atualizar (nome, preço ou quantidade)
- Excluir (com confirmação)

**Clientes**
- Cadastrar (nome, ID automático, CPF e telefone)
- Listar, atualizar e excluir

**Vendas**
- Registrar venda: escolher cliente e produto, informar a quantidade, ver o total e confirmar
- O estoque é atualizado automaticamente após a venda
- Listar as vendas realizadas e o total vendido

## Regras de negócio

- Nome do produto não pode se repetir (sem diferenciar maiúsculas e minúsculas).
- O preço deve ser maior que zero; a quantidade em estoque não pode ser negativa.
- O CPF deve ter 11 números e não pode se repetir.
- Só é possível vender se houver cliente e produto cadastrados.
- A quantidade vendida deve ser maior que zero e não pode passar do estoque disponível.
- Exclusões e vendas pedem confirmação (S/N).
- Entradas inválidas (letras no lugar de números, campos vazios) são tratadas sem encerrar o programa.

## Como executar

Requisito: Python 3 instalado.

```bash
cd sistema_loja
python main.py
```

> Os dados ficam somente em memória (listas). Ao fechar o programa, eles são perdidos, conforme pedido no enunciado.

## Organização do código

```
sistema_loja/
├── main.py       # Ponto de entrada: exibe o menu principal
├── dados.py      # Listas em memória (produtos, clientes, vendas) e geração de IDs
├── utils.py      # Funções de leitura e validação de entradas, formatação de moeda
├── produtos.py   # CRUD de produtos e submenu de produtos
├── clientes.py   # CRUD de clientes e submenu de clientes
├── vendas.py     # Registro e listagem de vendas
└── README.md
```

Cada produto, cliente e venda é guardado como um **dicionário** dentro de uma **lista**. O `main.py` chama o submenu de cada módulo, e cada submenu chama as funções de cadastro, listagem, atualização e exclusão.

## Uso de Inteligência Artificial

| # | Prompt utilizado | Objetivo | Resultado |
|---|------------------|----------|-----------|
| 1 | _preencher_ | _preencher_ | _preencher_ |
| 2 | _preencher_ | _preencher_ | _preencher_ |
| 3 | _preencher_ | _preencher_ | _preencher_ |
