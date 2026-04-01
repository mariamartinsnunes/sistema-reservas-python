from clientes import *
from apartamentos import *
from Reserva import *
from Relatorio import *
from dados import carregar_dados, salvar_dados

cliente, apartamento, reservas = carregar_dados()

print(cliente)

def verificarOpcao(opcao):
    while opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5':
        input("Opção inválida, <enter> para continuar")
        opcao = input("Digite uma opção: ")
        opcao = opcao.replace(" ", "")
    return opcao

while True:
    print()
    print("----------- Menu Principal -----------")
    print()
    print("1 - Submenu cliente")
    print("2 - Submenu apartamento")
    print("3 - Submenu reserva")
    print("4 - Relatório")
    print("5 - Sair")
    print()

    opcao = input("Digite uma opção: ")
    opcao = opcao.replace(" ", "")
    opcao = verificarOpcao(opcao)

    if opcao == '1':
        submenuCliente(cliente)

    elif opcao == '2':
        submenuApartamentos(apartamento)

    elif opcao == '3':
        submenuReserva(reservas,cliente,apartamento)

    elif opcao == '4':
        relatorio()

    elif opcao == '5':
        salvar_dados(cliente, apartamento, reservas)
        print("Dados salvos com sucesso! Saindo...")
        break
