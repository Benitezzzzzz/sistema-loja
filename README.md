# Sistema de Gerenciamento de Loja

Projeto avaliativo da disciplina **Coding** – Curso de Análise e Desenvolvimento de Sistemas (UNINASSAU João Pessoa).

## Integrantes

| Nome | Matrícula |
|------|-----------|
| Renan Benitez Andrade | 03362854 |
| Pedro Yan de Araujo Silva | 03364069 |
| Guilherme Camilo da Silva Pereira | 03363179 |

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

O grupo usou o **Claude Code** como ferramenta de apoio: para tirar dúvidas, revisar o código e sugerir melhorias. As respostas foram analisadas, testadas e ajustadas pelo grupo antes de entrar no repositório, sempre por meio de Pull Request.

| # | Etapa | Prompt utilizado | Objetivo | Resultado |
|---|-------|------------------|----------|-----------|
| 1 | Configuração | "Realize o pull do projeto do trabalho de Coding." | Baixar o repositório do GitHub no computador | Repositório `sistema-loja` clonado e histórico de commits conferido |
| 2 | Configuração | "Me passe o passo a passo dos comandos que devo executar no terminal." | Entender o fluxo de branch, commit, push e Pull Request | O grupo passou a trabalhar com branches e PRs e resolveu os erros de autenticação no GitHub |
| 3 | Desenvolvimento | "Compare o projeto com os requisitos do enunciado e indique o que está faltando." (com o PDF do enunciado) | Conferir se o sistema atendia a todos os requisitos | Identificada a falta da operação de consulta; o grupo implementou a consulta de produtos e clientes e o menu de relatórios |
| 4 | Revisão | "Faça uma revisão geral das funções e do código do projeto." | Verificar se as funções estavam corretas e bem organizadas após os PRs do grupo | Todos os menus foram testados e foram encontradas pendências no README e na exibição do telefone |
| 5 | Correção | "Realize uma análise no código para verificar o que pode ser resumido e melhorado." | Melhorar a clareza do código e da documentação | O grupo documentou a regra do telefone, formatou o telefone na listagem e na consulta de clientes e organizou o README |
