from datetime import*

def validarCPF(cpf):
    cpf = cpf.replace(" ","")
    cpf = cpf.replace(".","")
    cpf = cpf.replace("-","")
    numero = cpf.isdigit()

    while len(cpf) != 11 or numero == False:
        cpf = input('CPF inválido, digite seu CPF novamente (apenas números): ')
        cpf = cpf.replace(" ","")
        cpf = cpf.replace(".","")
        cpf = cpf.replace("-","")
        numero = cpf.isdigit()
            
    cpfC = cpf[:3] + '.' + cpf[3:6] + '.' + cpf[6:9] + '-' + cpf[9:]
    return cpfC



def confirmar(cpf):
    cpf = validarCPF(cpf)  
    confirmacao = input(f"Tem certeza que esse é o CPF {cpf}? (s/n): ").strip().lower()

    while confirmacao not in ('s', 'n'):
        confirmacao = input("Opção inválida! Tem certeza que esse é o CPF? (s/n): ").strip().lower()

    while confirmacao == 'n': 
        cpf = input("Digite novamente (apenas números): ")
        cpf = validarCPF(cpf) 
        print(f"Novo CPF validado: {cpf}")

        confirmacao = input(f"Tem certeza que esse é o CPF {cpf}? (s/n): ").strip().lower()

        while confirmacao not in ('s', 'n'):
            confirmacao = input("Opção inválida! Tem certeza que esse é o CPF? (s/n): ").strip().lower()

    print(f"CPF confirmado: {cpf}") 
    return cpf



def validarTelefone(tel):
    while tel == "":
        tel = input('Telefone inválido, digite seu telefone novamente (espaço apenas entre ddd e número (xx xxxxxxxxx)): ')
        tel = tel.replace(" ", "")
        
    while len(tel)!= 12 or tel[2] != " ":
        tel = input('DDD não localizado, digite seu telefone novamente (espaço apenas entre ddd e número (xx xxxxxxxxx)): ')

    tel = tel.replace(" ", "")
    numero = tel.isdigit()
    while len(tel) != 11 or numero == False:
        tel = input('Telefone inválido, digite seu telefone novamente (espaço apenas entre ddd e número (xx xxxxxxxxx)): ')
        
        while len(tel)!= 12 or tel[2] != " ":
            tel = input('DDD não localizado, digite seu telefone novamente (espaço apenas entre ddd e número (xx xxxxxxxxx)): ')

        tel = tel.replace(" ", "")
        numero = tel.isdigit()

    

    

    telC = '(' + tel[:2] + ')' + tel[2:7] + '-' + tel[7:]
    return telC



def validarData(data):
    data = data.replace(" ", "")
    numero = data.isdigit()

    while len(data) != 8 or numero == False:
        print()
        input("Data inválida, <enter> para continuar")
        data = input("Data de nascimento (números separados por espaço(xx xx xxxx)): ")
        data = data.replace(" ", "")
        numero = data.isdigit()

    return data



def mes(nascimento):
    nascimento = validarData(nascimento)
    m = int(nascimento[2:4])
    a = int(nascimento[4:])

    while m < 1 or m > 12 or a <= 1900:
        print()
        input("Data inválida, <enter> para continuar")
        data = input("Data de nascimento (números separados por espaço(xx xx xxxx)): ")

        nascimento = validarData(data)
        m = int(nascimento[2:4])
        a = int(nascimento[4:])

    return nascimento


def dia(nascimento):
    nascimento = validarData(nascimento)
    data = mes(nascimento)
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
           
    return valida



def formatarData(nascimento):
    data = validarData(nascimento)
    dataM = mes(data)
    dataD = dia(dataM)

    while dataD == False:
        print()
        input("Data inválida, <enter> para continuar")
        data = input("Data de nascimento (números separados por espaço(xx xx xxxx)): ")

        data = validarData(data)
        dataM = mes(data)
        dataD = dia(dataM)

    d = int(dataM[:2])
    m = int(dataM[2:4])
    a = int(dataM[4:])

    if d < 10:
        d = '0' + str(d)
    if m < 10:
        m = '0' + str(m)

    nascimento = str(d) + ' ' + str(m) + ' ' + str(a)
    return nascimento

    

def validarIdade(data):
    
    dia = int(data[:2])
    mes = int(data[3:5])
    ano = int(data[5:])
        
    maioridade = (maiorIdade(date(ano,mes,dia)))

    if maioridade < 18:
        print()
        print('É necessário ter 18 anos ou mais para realizar um cadastro!')
        input('Pressione <enter> para continuar')
        print()
        
        return False
    
    else:

        dataF = data[:2] + '/' + data[3:5] + '/' + data[6:]

        voltar = [dataF, True]

        return voltar
           


def maiorIdade(data):
    
    hoje = date.today()
    idade = hoje.year - data.year - ((hoje.month, hoje.day) < (data.month, data.day))

    return idade


def formatar_cpf(cpf):
    cpf = cpf.replace(".", "").replace("-", "").strip()
    if len(cpf) == 11 and cpf.isdigit():
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    return None


def validacao(dados,cpf):

    print("bananaaaa")

    cpf = formatar_cpf(cpf)
    print(cpf)
    CPF = dados.get(cpf)
    if CPF == None:
        return False
    else:
        return True



def inserirCliente(dados):
    print()
    print()
    print("---------- Inserir cliente ----------")
    print()
    
    cpf = input("CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()
    
    if validacao(dados,cpf):
        print("Cliente já cadastrado!")

    else:
        nome = input("Nome: ")
        
        while len(nome) == 0:
            print()
            nome = input("Nome inválido! Digite o nome novamente: ")
            
        endereco = input("Endereço: ")
        
        while len(endereco) == 0:
            print()
            endereco = input("Endereço inválido! Digite o endereço novamente: ")
            
        cidade = input("Cidade: ")
        
        while len(cidade) == 0:
            print()
            cidade = input("Cidade inválida! Digite a cidade novamente: ")
        
        telefone = input("Telefone (espaço apenas entre ddd e número (xx xxxxxxxxx)): ")
        telefone = validarTelefone(telefone)

        nascimento = input("Data de nascimento (números separados por espaço(xx xx xxxx)): ")
        nascimento = formatarData(nascimento)
        
        if validarIdade(nascimento):
            tuplaDados = (nome,endereco,cidade,telefone,validarIdade(nascimento)[0])
            dados[cpf] = tuplaDados

    print()
    print()



def exibirCliente(dados):
    print()
    print()
    print("----------- Exibição de dados -----------")
    print()
    
    cpf = input("CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()
    
    dadosCliente = []

    if validacao(dados,cpf):
        exibir = dados.get(cpf)
        dadosCliente.append(exibir)
            
        for indice in dadosCliente:
            print("CPF: ", cpf)
            print("Nome: ", indice[0])
            print("Endereço: ", indice[1])
            print("Cidade: ", indice[2])
            print("Telefone: ", indice[3])
            print("Data de nascimento: ", indice[4])
            print()
            

    else:
        print("Cliente não cadastrado")
        cadastro = input("Deseja cadastrá-lo? (s/n): ")
        cadasttro = cadastro.lower()
        cadastro = cadastro.replace(" ", "")
        print()

        while cadastro != "s" and cadastro != "n":
            input("Resposta inválida, <enter> para continuar")
            cadastro = input("Deseja cadastrá-lo? (s/n): ")
            cadasttro = cadastro.lower()
            cadastro = cadastro.replace(" ", "")
            print()

        if cadastro == "s":
            inserirCliente(dados)

    print()
    print()


         
def exibirTodos(dados):
    print()
    print()
    print("--------- Dados dos Clientes ---------")
    print()

    todosDados = []
    dadosCliente = []

    for elem in dados:
        dadosCliente.append(elem)
        dadosCliente.append(dados[elem])
        todosDados.append(dadosCliente)
        dadosCliente = []

    for elem in todosDados:
        print("CPF: ",elem[0])
        print("Nome: ",elem[1][0])
        print("Endereço: ",elem[1][1])
        print("Cidade: ",elem[1][2])
        print("Telefone: ",elem[1][3])
        print("Data de nascimento: ",elem[1][4])
        print()

    print()
    print()



def alterar(dados):
    print()
    print()
    print("---------- Alteração de dados -----------")
    print()
    
    cpf = input("CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()

    if validacao(dados,cpf):
        cliente = dados.get(cpf)
        dadosCliente = list(cliente)
        continuar = 's'

        while continuar != 'n':
            print("1 - CPF")
            print("2 - Nome")
            print("3 - Endereço")
            print("4 - Cidade")
            print("5 - Telefone")
            print("6 - Nascimento")
            print()
            
            mudar = input("Qual dado você deseja alterar? ")
            mudar = mudar.replace(" ", "")

            if mudar == '1':
                cpfN = input("CPF (apenas números): ")
                Ncpf = validarCPF(cpfN)
                cpfNovo = confirmar(Ncpf)
                print()

                if validacao(dados,cpfNovo):
                    input("Código já cadastradado <enter> para continuar")
                
                else:
                    new = dados.get(cpf)
                    dados [cpfNovo] = new
                    del dados[cpf]
                    cpf = cpfNovo

            
            elif mudar == '2':
                nome = input("Nome: ")
                letra = nome.isalpha()

                while len(nome) == 0 and letra == False:
                    print()
                    nome = input("Nome inválido! Digite o nome novamente: ")
                    letra = nome.isalpha()
            
                remover = dadosCliente[0]
                dadosCliente.remove(remover)
                dadosCliente.insert(0,nome)
                print()
                
            elif mudar == '3':
                endereco = input("Endereço: ")

                while len(endereco) == 0 and letra == False:
                    print()
                    endereco = input("Endereço inválido! Digite o endereço novamente: ")
                    
                remover = dadosCliente[1]
                dadosCliente.remove(remover)
                dadosCliente.insert(1,endereco)
                print()
                
            elif mudar == '4':
                cidade = input("Cidade: ")
                letra = cidade.isalpha()
                
                while len(cidade) == 0 and letra == False:
                    print()
                    cidade = input("Cidade inválida! Digite a cidade novamente: ")
                    letra = cidade.isalpha()
                    
                remover = dadosCliente[2]
                dadosCliente.remove(remover)
                dadosCliente.insert(2,cidade)
                print()
                
            elif mudar == '5':
                telefone = input("Telefone: ")
                telefone = validarTelefone(telefone)
                
                remover = dadosCliente[3]
                dadosCliente.remove(remover)
                dadosCliente.insert(3,telefone)
                print()
                
            elif mudar == '6':
                nascimento = input("Data de nascimento (números separados por espaço(xx xx xxxx)): ")
                nascimento = formatarData(nascimento)
        
                if validarIdade(nascimento):
                    remover = dadosCliente[4]
                    dadosCliente.remove(remover)
                    dadosCliente.insert(4,nascimento)
                print()

            continuar = input("Deseja alterar mais algum dado? (s/n): ")
            
            while continuar != 's' and continuar != 'n':
                continuar = input("Opção inválida! Deseja alterar mais algum dado? (s/n): ")
                continuar = continuar.lower()
                continuar = continuar.replace(" ", "")
                
            continuar = continuar.lower()
            continuar = continuar.replace(" ", "")

            print()

        dadosT = tuple(dadosCliente)
        dados[cpf] = dadosT

    else:
        input("Cliente não cadastrado, <enter> para continuar")
        cadastro = input("Deseja cadastrá-lo? (s/n): ")
        cadastro = cadastro.lower()
        cadastro = cadastro.replace(" ", "")

        while cadastro != "s" and cadastro != "n":
            input("Resposta inválida, <enter> para continuar")
            print()
            cadastro = input("Deseja cadastrá-lo? (s/n): ")
            cadastro = cadastro.lower()
            cadastro = cadastro.replace(" ", "")

        if cadastro == "s":
            inserirCliente(dados)

    print()
    print()



def excluir(dados):
    print()
    print()
    print("----------- Exclusão de dados -----------")
    print()
    
    cpf = input("CPF (apenas números): ")
    cpfF = validarCPF(cpf)
    cpf = confirmar(cpfF)
    print()

    if validacao(dados,cpf):
        cliente = dados.get(cpf)
        lista = list(cliente)

        confirmacao = input("Tem certeze que deseja excluir os dados? (s/n): ")
        confirmacao = confirmacao.lower()
        confirmacao = confirmacao.replace(" ", "")
        
        while confirmacao != "s" and confirmacao != "n":
            input("Resposta inválida, <enter> para continuar")
            print()
            confirmacao = input("Tem certeze que deseja excluir os dados? (s/n): ")
            confirmacao = confirmacao.lower()
            confirmacao = confirmacao.replace(" ", "")

        if confirmacao == "s":
            del dados[cpf]

        else:
            print()
            confirmacao = input("Deseja excluir os dados de outro cliente ou voltar ao menu de opções? (1-excluir / 2-menu): ")
            confirmacao = confirmacao.replace(" ", "")
            
            while confirmacao != '1' and confirmacao != '2':
                input("Resposta inválida, <enter> para continuar")
                print()
                confirmacao = input("Deseja excluir os dados de outro cliente ou voltar ao menu de opções? (1-excluir / 2-menu): ")
                confirmacao = confirmacao.replace(" ", "")
                
            if confirmacao == '1':
                excluir(dados)

    else:
        print("Cliente não cadastrado")

    print()
    print()

if "cliente" not in globals():
    cliente = {}

def submenuCliente(cliente):
    
    def verificarOpcao(opcao):
        while opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5' and opcao != '6':
            input("Opção inválida, <enter> para continuar")
            opcao = input("Digite uma opção: ")
            opcao = opcao.replace(" ", "")
        return opcao
    
    print()
    print("----------- Submenu clientes -----------")
    print()
    print("1 - Inserir cliente")
    print("2 - Exibir dados de um cliente")
    print("3 - Exibir todos os clientes")
    print("4 - Alterar dados de um cliente")
    print("5 - Excluir todos os dados de um cliente")
    print("6 - Voltar ao programa principal")
    print()

    opcao = input("Digite uma opção: ")
    opcao = opcao.replace(" ", "")
    opcao = verificarOpcao(opcao)

    while opcao != '6':
        if opcao == '1':
            inserirCliente(cliente)

        elif opcao == '2':
            exibirCliente(cliente)

        elif opcao == '3':
            exibirTodos(cliente)

        elif opcao == '4':
            alterar(cliente)

        elif opcao == '5':
            excluir(cliente)

        print()
        print("----------- Submenu clientes -----------")
        print()
        print("1 - Inserir cliente")
        print("2 - Exibir dados de um cliente")
        print("3 - Exibir todos os clientes")
        print("4 - Alterar dados de um cliente")
        print("5 - Excluir todos os dados de um cliente")
        print("6 - Voltar ao programa principal")
        print()

        opcao = input("Digite uma opção: ")
        opcao = opcao.replace(" ", "")
        opcao = verificarOpcao(opcao)
        print()
