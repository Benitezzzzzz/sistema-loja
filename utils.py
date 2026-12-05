# Funções auxiliares para ler e validar o que o usuário digita.

import math


def linha():
    print("=" * 50)


def pausar():
    input("\nPressione ENTER para continuar...")


def ler_texto(mensagem):
    """Lê um texto que não pode ficar vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Erro: este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=0):
    """Lê um número inteiro maior ou igual ao mínimo informado."""
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f"Erro: o valor deve ser maior ou igual a {minimo}.")
            else:
                return valor
        except ValueError:
            print("Erro: digite um número inteiro válido.")


def ler_decimal(mensagem, minimo=0.01):
    """Lê um número decimal (aceita vírgula ou ponto)."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if not math.isfinite(valor):
                # float() aceita "nan" e "inf", que não são preços válidos
                print("Erro: digite um número válido. Ex: 10,50")
            elif valor < minimo:
                print(f"Erro: o valor deve ser maior ou igual a {minimo:.2f}.")
            else:
                return valor
        except ValueError:
            print("Erro: digite um número válido. Ex: 10,50")


def confirmar(mensagem):
    """Pergunta S/N e retorna True se a resposta for S."""
    while True:
        resposta = input(mensagem + " (S/N): ").strip().upper()
        if resposta == "S":
            return True
        if resposta == "N":
            return False
        print("Erro: digite S para sim ou N para não.")


def formatar_moeda(valor):
    """Formata um valor no padrão brasileiro. Ex: 1234.5 -> R$ 1.234,50"""
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + texto
