# Sistema de Gerenciamento de Loja

Projeto avaliativo da disciplina **Coding** – Curso de Análise e Desenvolvimento de Sistemas (UNINASSAU João Pessoa).

## Integrantes

| Nome | Matrícula |
|------|-----------|
| Renan Benitez Andrade | 03362854 |
| Pedro Yan de Araujo Silva | 03364069 |
| Israel de Oliveira Macedo Damazio | 03364073 |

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
- Consultar por ID ou por parte do nome (mostra se está sem estoque ou com estoque baixo)
- Atualizar (nome, preço ou quantidade)
- Excluir (com confirmação)

**Clientes**
- Cadastrar (nome, ID automático, CPF e telefone com DDD)
- Listar, atualizar e excluir
- Consultar por ID, CPF ou parte do nome

**Vendas**
- Registrar venda: escolher cliente e produto, informar a quantidade, ver o total e confirmar
- O estoque é atualizado automaticamente após a venda
- Listar as vendas realizadas e o total vendido

**Relatórios**
- Produtos com estoque baixo (até 5 unidades)
- Vendas por cliente (quantidade de compras e total gasto)
- Produtos mais vendidos (ranking por quantidade)
- Resumo geral (estoque, clientes, vendas, faturamento e ticket médio)

## Regras de negócio

- Nome do produto não pode se repetir (sem diferenciar maiúsculas e minúsculas).
- O preço deve ser maior que zero; a quantidade em estoque não pode ser negativa.
- O CPF deve ter 11 números e não pode se repetir.
- O telefone deve ter DDD e 10 ou 11 números (parênteses, traço e espaço são aceitos e removidos).
- Só é possível vender se houver cliente e produto cadastrados.
- A quantidade vendida deve ser maior que zero e não pode passar do estoque disponível.
- Exclusões e vendas pedem confirmação (S/N).
- Entradas inválidas (letras no lugar de números, campos vazios) são tratadas sem encerrar o programa.

## Como executar

Requisito: Python 3 instalado.

```bash
git clone https://github.com/Benitezzzzzz/sistema-loja.git
cd sistema-loja
python main.py
```

> Os dados ficam somente em memória (listas). Ao fechar o programa, eles são perdidos, conforme pedido no enunciado.

## Organização do código

```
sistema-loja/
├── main.py       # Ponto de entrada: exibe o menu principal
├── dados.py      # Listas em memória (produtos, clientes, vendas) e geração de IDs
├── utils.py      # Funções de leitura e validação de entradas, formatação de moeda
├── produtos.py   # CRUD de produtos e submenu de produtos
├── clientes.py   # CRUD de clientes e submenu de clientes
├── vendas.py     # Registro e listagem de vendas
├── relatorios.py # Relatórios de estoque, vendas e resumo geral
└── README.md
```

Cada produto, cliente e venda é guardado como um **dicionário** dentro de uma **lista**. O `main.py` chama o submenu de cada módulo, e cada submenu chama as funções de cadastro, listagem, consulta, atualização e exclusão. O módulo `relatorios.py` apenas lê as listas e agrupa os dados usando dicionários.

## Uso de Inteligência Artificial

| # | Prompt utilizado | Objetivo | Resultado |
|---|------------------|----------|-----------|
| 1 | "Realiza os pulls relacionados ao trabalho de Coding" | Localizar o repositório do projeto no GitHub e baixá-lo no computador | A IA encontrou o repositório `sistema-loja`, clonou na pasta do projeto e mostrou o histórico de commits |
| 2 | "Podemos dar continuidade ao projeto" (com o PDF do enunciado) | Comparar o código com os requisitos do enunciado e identificar o que faltava | A IA apontou a falta da operação de consulta e de PRs, criou a consulta de produtos/clientes e o menu de relatórios, e testou o sistema |
| 3 | "Me passa o passo a passo de comandos que tenho que executar no terminal" | Aprender o fluxo de branch, commit, push e Pull Request para todos do grupo contribuírem | A IA explicou os comandos do Git e como resolver erros de autenticação no GitHub |
| 4 | "Bom dia, realiza os commits necessários e verifica o que ficou pendente e faltando" | Sincronizar o projeto com o GitHub e revisar o que faltava após os PRs do grupo | A IA atualizou o repositório local, testou todos os menus e apontou pendências no README, na tabela de IA e na exibição do telefone |
| 5 | "Realiza as alterações necessárias" | Corrigir as pendências encontradas na revisão | A IA documentou a regra do telefone, formatou o telefone na listagem e na consulta de clientes e abriu um Pull Request com as mudanças |
