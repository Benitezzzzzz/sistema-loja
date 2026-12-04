# Sistema de Gerenciamento de Loja - ponto de entrada do programa.

from utils import linha
from produtos import menu_produtos
from clientes import menu_clientes
from vendas import menu_vendas
from relatorios import menu_relatorios


def exibir_menu_principal():
    print()
    linha()
    print("MINHA LOJA".center(50))
    print("Sistema de Gerenciamento".center(50))
    linha()
    print("\nMENU PRINCIPAL")
    print("1 - Gerenciar Produtos")
    print("2 - Gerenciar Clientes")
    print("3 - Vendas")
    print("4 - Relatórios")
    print("0 - Sair do Sistema")
    linha()


def main():
    while True:
        exibir_menu_principal()
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            menu_produtos()
        elif opcao == "2":
            menu_clientes()
        elif opcao == "3":
            menu_vendas()
        elif opcao == "4":
            menu_relatorios()
        elif opcao == "0":
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou fim da entrada: encerra sem mostrar erro
        print("\nPrograma encerrado. Até logo!")
