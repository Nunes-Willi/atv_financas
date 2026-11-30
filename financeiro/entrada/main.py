from financeiro.composicao import montar_aplicacao
from financeiro.entrada.cenario import cenario_lancamentos
from financeiro.entrada.menu import Menu



def main():
    app = montar_aplicacao()

    print("Sistema Financeiro")
    print("1. Executar cenário")
    print("2. Abrir menu")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cenario_lancamentos(app, print)
    elif opcao == "2":
        Menu(app).executar()
    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()