from clientes import*
from apartamentos import*


def validarData(data, m):
    data = data.replace(" ", "")
    numero = data.isdigit()

    while len(data) != 8 or numero == False:
        print()
        input("Data inválida, <enter> para continuar")
        print(m, "(números separados por espaço(xx xx xxxx)): ", end = "")
        data = input()
        data = data.replace(" ", "")
        numero = data.isdigit()

    return data



def mes(data, mens):
    data = validarData(data, mens)
    m = int(data[2:4])
    a = int(data[4:])

    while m < 1 or m > 12 or a <= 1900:
        print()
        input("Data inválida, <enter> para continuar")
        print(mens, "(números separados por espaço(xx xx xxxx)): ", end = "")
        data = input()

        data = validarData(data, mens)
        m = int(data[2:4])
        a = int(data[4:])

    return data


def dia(data, mens):
    data = validarData(data, mens)
    data = mes(data, mens)
    valida = False

    d = int(data[:2])
    m = int(data[2:4])
    a = int(data[4:])

    if m == 1 or m == 3 or m == 5 or m == 7 or m == 8 or m == 10 or m == 12:
        if d > 0:
            if d <= 31:
                valida = True

    elif m == 4 or m == 6 or m == 9 or m == 11:
        if d > 0:
            if d <= 30:
                valida = True

    elif m == 2:
        if d > 0:
            if d == 29:
                if a % 4 == 0 and a % 100 != 0 or a % 400 == 0:
                    if d >= 1 or d <= 29:
                        valida = True
                    
            elif d <= 28:
                if d >= 1 or d <= 28:
                    valida = True
            
        print(valida)
    return valida



def formatarData(data, mens):
    data = validarData(data, mens)
    dataM = mes(data, mens)
    dataD = dia(dataM, mens)

    while dataD == False:
        print()
        input("Data inválida, <enter> para continuar")
        print(mens, "(números separados por espaço(xx xx xxxx)): ", end = "")
        data = input()

        data = validarData(data, mens)
        dataM = mes(data, mens)
        dataD = dia(dataM, mens)

    d = int(dataM[:2])
    m = int(dataM[2:4])
    a = int(dataM[4:])

    if d < 10:
        d = '0' + str(d)
    if m < 10:
        m = '0' + str(m)

    data = str(d) + '/' + str(m) + '/' + str(a)
    return data



def saidaData(dataEntrada, dataSaida):
    
    d = int(dataEntrada[:2])
    m = int(dataEntrada[3:5])
    a = int(dataEntrada[6:])

    dd = int(dataSaida[:2])
    mm = int(dataSaida[3:5])
    aa = int(dataSaida[6:])

    if aa < a:
        return False

    elif aa == a:
        if mm < m:
            return False

        elif mm == m :
            if dd < d:
                return False

    return True



def inserirReserva (clientes,apartamento,reservas):
    print()
    print()
    print("---------- Inserir reserva ----------")
    print()
    
    cpf = input("Digite o seu CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    validacao(clientes,cpf)
    
    if validacao(clientes,cpf):
    
        codigo = input("Digite o código do apartamento (apenas números(xxxxx)): ")
        codigo = validacaoCodigo(codigo)
        codigo = confirmacao(codigo)
        print()
        
        if validacao(apartamento,codigo):
            R = (cpf,codigo)

            if validacao (reservas,R):
                input("Reserva já cadastrada, <enter> para continuar")

            else:
                entrada = input("Digite a data de entrada(números separados por espaço(xx xx xxxx)): ")
                m = 'Data de entrada'
                entrada = formatarData(entrada, m)
                
                saida = input("Digite a data de saida(números separados por espaço(xx xx xxxx)): ")
                m = 'Data de saída'
                saida = formatarData(saida, m)

                while saidaData(entrada, saida) == False:
                    print()
                    input("Data inválida, <enter> para continuar")
                    
                    saida = input("Digite a data de saida(números separados por espaço(xx xx xxxx)): ")
                    m = 'Data de saída'
                    saida = formatarData(saida, m)
                
                print()

                num = apartamento.get(codigo)[1]
                nomes = []

                while len(nomes) != num :
                    nome = input ("Digite o nome do ocupante: ")
                    nomes.append(nome)

                nomes = tuple(nomes)
                dados = (entrada, saida, nomes)
                reservas[R] = dados
                
        else:
            print("Apartamento não cadastrado!")
        
    else:
        print("Cliente não cadastrado!")


        
def exibirReserva (clientes,apartamento,reservas):
    print()
    print()
    print("----------- Exibição de dados -----------")
    print()
    
    cpf = input("Digite o seu CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
       
    if validacao(clientes,cpfF):
    
        codigo = input("Digite o código do apartamento (apenas números(xxxxx)): ")
        codigoF = (validacaoCodigo(codigo))
        print()
        
        if validacao(apartamento,codigoF):
            cpfCod = (cpf,codigoF)
            if validacao(reservas,cpfCod):

                print("CPF: ",cpf)
                print("Código: ",codigoF)

                exibir = reservas.get(cpfCod)
                l = []
                l.append(exibir)
                
                for indice in l:
                    print("Data de entrada: ", indice[0])
                    print("Data de saída: ", indice[1])
                    print("Ocupantes: ", end = "")
                    removV = len(indice[2])
                    ultimo = indice[2][removV - 1]
                    for ocupante in indice[2]:
                        if ocupante == ultimo:
                            print(ocupante)
                        else:
                            print(ocupante,", ", end = "")
                    print()
                    
          
def exibirTodas (reservas):
    print()
    print()
    print("--------- Dados das Reservas ---------")
    print()
    
    principal = []
    dados = []

    for elem in reservas:
        dados.append(elem)
        dados.append(reservas[elem])
        principal.append(dados)
        dados = []   

    for elem in principal:
        print("CPF:",elem[0][0])
        print("Código:",elem[0][1])
        print("Entrada:",elem[1][0])
        print("Saída:",elem[1][1])
        print ("Ocupantes: ", end = "")
        removV = len(elem[1][2])
        ultimo = elem[1][2][removV - 1]
        for i in elem[1][2]:
            if i == ultimo:
                print(i)
            else:
                print(i,", ", end = "")
            
    print()
    print()
    

def alterar(clientes,apartamento,reservas):
    print()
    print()
    print("---------- Alteração de dados -----------")
    print()

    cpf = input("Digite o seu CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()
    
    if validacao(clientes,cpf):
    
        codigo = input("Digite o código do apartamento (apenas números(xxxxx)): ")
        codigoF = (validacaoCodigo(codigo))
        print()
        
        if validacao(apartamento,codigoF):
            cpfCod = (cpf,codigoF)
            reserva = reservas.get(cpfCod)
            dados = list(reserva)
            continuar = 's'

            while continuar != 'n':
                print("1 - Reserva")
                print("2 - Data de entrada")
                print("3 - Data de saida")
                print("4 - Nome dos ocupantes")
                print()

                mudar = input("Qual dado você deseja alterar? (1, 2, 3 ou 4): ")

                if mudar == "1":
                    cpf = input("Digite o seu CPF (apenas números): ")
                    cpfF = validarCPF(cpf)
                    cpf = confirmar(cpfF)
                    print()
                    
                    if validacao(clientes,cpf):
                        
                        codigo = input("Digite o código do apartamento (apenas números(xxxxx)): ")
                        codigo = validacaoCodigo(codigo)
                        codigo = confirmacao(codigo)
                        print()
                        
                        if validacao(apartamento,codigo):
                            R = (cpf,codigo)
                            CodCpf = validacao(reservas,R)
                            if CodCpf:
                                input("Reserva já cadastrada <enter> para continuar")
                            else:
                                new = reservas.get(R)
                                reservas[R] = new
                                del reservas[cpfCod]
                                cpfCod = R
                        else:
                            print("Usuário não cadastrado!")
                        
                    else:
                        print("Usuário não cadastrado!")
                    
                
                elif mudar == "2":

                    entrada = input("Digite a data de entrada(números separados por espaço(xx xx xxxx)): ")
                    m = 'Data de entrada'
                    entrada = formatarData(entrada, m)
                    
                    remover = dados[0]
                    dados.remove(remover)
                    dados.insert(0,entrada)
                    print()

                elif mudar == "3":

                    saida = input("Digite a data de saida(números separados por espaço(xx xx xxxx)): ")
                    m = 'Data de saída'
                    saida = formatarData(saida, m)

                    while saidaData(entrada, saida) == False:
                        print()
                        print("Data inválida, <enter> para continuar.")
                        
                        saida = input("Digite a data de saida(números separados por espaço(xx xx xxxx)): ")
                        m = 'Data de saída'
                        saida = formatarData(saida, m)

                    remover = dados[1]
                    dados.remove(remover)
                    dados.insert(1,saida)
                    print()

                elif mudar == "4":

                    num = apartamento.get(codigoF)[1]
                    print(num)
                    nomes = []

                    while len(nomes) != num :
                        nome = input ("Digite o nome do ocupante: ")
                        nomes.append(nome)

                    nomes = tuple(nomes)
                    
                    remover = dados[2]
                    dados.remove(remover)
                    dados.insert(2,nomes)
                    print()
                        

                continuar = input("Deseja alterar mais algum dado? (s/n): ")
            
                while continuar != 's' and continuar != 'n':
                    continuar = input("Opção inválida! Deseja alterar mais algum dado? (s/n): ")
                    continuar = continuar.lower()
                    continuar = continuar.replace(" ", "")
                    
                continuar = continuar.lower()
                continuar = continuar.replace(" ", "")
                print()

            dadosT = tuple(dados)
            reservas[cpfCod] = dadosT


        else:
            input("Apartamento não cadastrado, <enter> para continuar")


    else:
        input("Cliente não cadastrado, <enter> para continuar")


    print()
    print()



def excluir(clientes,apartamento,reservas):
    print()
    print()
    print("----------- Exclusão de dados -----------")
    print()
    
    cpf = input("Digite o seu CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()
    
    if validacao(cliente,cpf):
    
        codigo = input("Digite o código do apartamento (apenas números(xxxxx)): ")
        codigoF = (validacaoCodigo(codigo))
        print()
        
        if validacao(apartamento,codigoF):
            cpfCod = (cpf,codigoF) 
            
            confirmacao = input("Tem certeze que deseja excluir os dados? (s/n): ")
            conf = confirmacao.lower()
            conf = conf.replace(" ", "")
            
            while confirmacao != "s" and confirmacao != "n":
                input("Resposta inválida, <enter> para continuar")
                print()
                confirmacao = input("Tem certeze que deseja excluir os dados? (s/n): ")
                conf = confirmacao.lower()
                conf = conf.replace(" ", "")

            if confirmacao == "s":
                del reservas[cpfCod]

            else:
                print()
                confirmacao = input("Deseja excluir os dados de outro apartamento ou voltar ao menu de opções? (1-excluir / 2-menu): ")
                confirmacao = confirmacao.replace(" ", "")
                
                while confirmacao != '1' and confirmacao != '2':
                    input("Resposta inválida, <enter> para continuar")
                    print()
                    confirmacao = input("Deseja excluir os dados de outro apartamento ou voltar ao menu de opções? (1-excluir / 2-menu): ")
                    confirmacao = confirmacao.replace(" ", "")
                    
                if confirmacao == '1':
                    excluir(cliente,apartamento,reservas)

        else:
            print("Apartamento não cadastrado!")

    else:
        print("Cliente não cadastrado!")

if "reservas" not in globals():
        reservas = {}        
            
def salvar(reservas):
    arq = open("dados.txt","w")

    for res in reservas:
        cpf = res[0]
        codigo = res[1]
        lista = reservas[res][2]
        ocupantes = "@".join(lista)
        
        linha = cpf + '*' + codigo + ';' + reservas[res][0] + ';' + reservas[res][1] + ';' + ocupantes + '\n'
        arq.write(linha)

    arq.close()


def submenuReserva(reservas,cliente,apartamento):

    def verificarOpcao(opcao):
        while opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5' and opcao != '6':
            input("Opção inválida, <enter> para continuar")
            opcao = input("Digite uma opção: ")
            opcao = opcao.replace(" ","")
        return opcao


    



    print("Clientes carregados:", cliente) 
    print("Apartamentos carregados:", apartamento) 
    print("Reservas carregadas:", reservas) 


    print()
    print("----------- Submenu reservas -----------")
    print()
    print("1 - Inserir reserva")
    print("2 - Exibir dados de uma reserva")
    print("3 - Exibir todos as reservas")
    print("4 - Alterar dados de uma reserva")
    print("5 - Excluir todos os dados de uma reserva")
    print("6 - Voltar ao programa principal")
    print()

    opcao = input("Digite uma opção: ")
    opcao = opcao.replace(" ", "")
    opcao = verificarOpcao(opcao)

    while opcao != '6':
        if opcao == '1':
            inserirReserva(cliente,apartamento,reservas)

        elif opcao == '2':
            exibirReserva(cliente,apartamento,reservas)

        elif opcao == '3':
            exibirTodas(reservas)

        elif opcao == '4':
            alterar(cliente,apartamento,reservas)

        elif opcao == '5':
            excluir(cliente,apartamento,reservas)

        print()
        print("----------- Submenu reservas -----------")
        print()
        print("1 - Inserir reserva")
        print("2 - Exibir dados de uma reserva")
        print("3 - Exibir todos as reservas")
        print("4 - Alterar dados de uma reserva")
        print("5 - Excluir todos os dados de uma reserva")
        print("6 - Voltar ao programa principal")
        print()

        opcao = input("Digite uma opção: ")
        opcao = verificarOpcao(opcao)
        opcao = opcao.replace(" ", "")
    salvar(reservas)
