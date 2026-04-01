def validacaoCodigo(codigo):
    codigo = codigo.replace(" ","")
    codigo = codigo.replace("-","")
    numero = codigo.isdigit()

    while len(codigo) != 5 or numero == False:
        codigo = input("Código inválido, digite-o novamente (apenas números (xxxxx)): ")
        codigo = codigo.replace("-","")
        numero = codigo.isdigit()

    codigo = codigo[:3] + "-" + codigo[3:]
    return codigo



def confirmacao(codigo):
    codigo = validacaoCodigo(codigo)
    confirmacao = input("Tem certeza que esse é o código? (s/n): ")
    confirmacao = confirmacao.lower()
    confirmacao = confirmacao.replace(" ", "")
        
    while confirmacao != "s" and confirmacao != "n":
        print("Opção inválida, digite (s/n) ")
        confirmacao = input("Tem certeza que esse é o código? (s/n): ")
        confirmacao = confirmacao.lower()
        confirmacao = confirmacao.replace(" ", "")
    
    while confirmacao == 'n':
        codigo = input("Digite novamente (apenas números (xxxxx)): ")
        codigo = validacaoCodigo(codigo)
        confirmacao = input("Tem certeza que esse é o código? (s/n): ")
        confirmacao = confirmacao.lower()
        confirmacao = confirmacao.replace(" ", "")
        
        while confirmacao != "s" and confirmacao != "n":
            print("Opção inválida digite (s/n) ")
            confirmacao = input("Tem certeza que esse é o código? (s/n): ")
            confirmacao = confirmacao.lower()
            confirmacao = confirmacao.replace(" ", "")

    return codigo



def standard(diaria):
                
    num = diaria.isdigit()
    
    if (num):   
        valor = float(diaria)

    else:
        while num == False:
            input("Valor inválido, <enter> para continuar")
            valor = input("Valor da diária inválido, digite o valor acima de 100 (apenas números): ") 
            num = valor.isdigit()
        valor = float(valor)

        
    while valor < 100:
        valor = input("Valor da diária inválido, digite o valor acima de 100 (apenas números): ")
        num = valor.isdigit()
        if (num):   
            valor = float(valor)
            print(valor)
        else:
            while num == False:
                input("Valor inválido, <enter> para continuar")
                valor = input("Valor da diária inválido, digite o valor acima de 100 (apenas números): ") 
                num = valor.isdigit()
        valor = float(valor)
        print(valor)
        
    return valor



def luxo(diaria):
        
    num = diaria.isdigit()
    
    if (num):   
        valor = float(diaria)

    else:
        while num == False:
            input("Valor inválido, <enter> para continuar")
            valor = input("Valor da diária inválido, digite o valor acima de 100 (apenas números): ") 
            num = valor.isdigit()   
        valor = float(valor)

    while valor < 1000:
        valor = input("Valor da diária inválido, digite o valor acima de 1000 (apenas números): ")
        num = valor.isdigit()
        valor = float(valor)
        
    return valor



def superluxo(diaria):
        
    num = diaria.isdigit()
    
    if (num):   
        valor = float(diaria)

    else:
        while num == False:
            input("Valor inválido, <enter> para continuar")
            valor = input("Valor da diária inválido, digite o valor acima de 10000 (apenas números): ") 
            num = valor.isdigit()
        valor = float(valor)
        
    while valor < 100:
        valor = input("Valor da diária inválido, digite o valor acima de 10000 (apenas números): ")
        num = valor.isdigit()
        valor = float(valor)
        
    return valor



def validacao(apartamentos,codigo):
    codigo = apartamentos.get(codigo)
    
    if codigo == None:
        return False
    else:
        return True

def validarPessoas(numero,t):
    numero = numero.replace(" ","")
    if t == 'standard':
        numero = numero.replace(" ","")
        num = numero.isdigit()
        if (num):   
            pessoas = int(numero)

        else:
            while num == False:
                input("Valor inválido, <enter> para continuar")
                numero = input("Quantidade de pessoas (de 1 a 4): ")
                numero = numero.replace(" ","")
                num = numero.isdigit()
            pessoas = int(numero)
        
        while pessoas < 1 or pessoas > 4:
            input("Valor inválido, <enter> para continuar")
            numero = input("Quantidade de pessoas (de 1 a 4): ")
            numero = numero.replace(" ","")
            num = numero.isdigit()
            
            if num == False:
                while num == False:
                    input("Valor inválido, <enter> para continuar")
                    numero = input("Quantidade de pessoas (de 1 a 4): ")
                    numero = numero.replace(" ","")
                    num = numero.isdigit()
            pessoas = int(numero)
            
        

                                 
    if t == 'luxo':
        numero = numero.replace(" ","")
        num = numero.isdigit()
        if (num):   
            pessoas = int(numero)

        else:
            while num == False:
                input("Valor inválido, <enter> para continuar")
                numero = input("Quantidade de pessoas (de 1 a 8): ")
                numero = numero.replace(" ","")
                num = numero.isdigit()
            pessoas = int(numero)
            
        while pessoas < 1 or pessoas > 8:
            input("Valor inválido, <enter> para continuar")
            pessoas = input("Quantidade de pessoas (de 1 a 8): ")
            numero = numero.replace(" ","")
            num = numero.isdigit()

            if num == False:
                while num == False:
                    input("Valor inválido, <enter> para continuar")
                    numero = input("Quantidade de pessoas (de 1 a 8): ")
                    numero = numero.replace(" ","")
                    num = numero.isdigit()
            pessoas = int(pessoas)


    if t == 'superluxo':
        numero = numero.replace(" ","")
        num = numero.isdigit()
        if (num):   
            pessoas = int(numero)

        else:
            while num == False:
                input("Valor inválido, <enter> para continuar")
                numero = input("Quantidade de pessoas (de 1 a 15): ")
                numero = numero.replace(" ","")
                num = numero.isdigit()
            pessoas = int(numero)
            
        while pessoas < 1 or pessoas > 15:
            input("Valor inválido, <enter> para continuar")
            numero = input("Quantidade de pessoas (de 1 a 15): ")
            numero = numero.replace(" ","")
            num = numero.isdigit()
            
            if num == False:
                while num == False:
                    input("Valor inválido, <enter> para continuar")
                    pessoas = input("Quantidade de pessoas (de 1 a 15): ")
                    numero = numero.replace(" ","")
                    num = numero.isdigit()
            pessoas = int(numero)
        
        
    return pessoas
    


def inserirApartamento(apartamento):
    print()
    print()
    print("---------- Inserir apartamento ----------")
    print()
    
    codigo = input("Código (apenas numeros (xxxxx)): ")
    codigo = validacaoCodigo(codigo)
    codigo = confirmacao(codigo)
    print()
        
    
    if validacao(apartamento,codigo):
        print("Código já cadastrado!")

    else:
        tipo = input("Tipo (1-standard, 2-luxo, 3-superluxo): ")

        while tipo != '1' and tipo != '2' and tipo != '3':
            input("Opção inválida, <enter> para continuar")
            tipo = input("Tipo (1-standard, 2-luxo, 3-superluxo): ")
        
        if tipo == '1':
            tipo = 'standard'
            pessoas = input("Quantidade de pessoas (de 1 a 4): ")
            validPess = validarPessoas(pessoas,tipo)
            valor = input("Valor da diária (acima de 100): ")
            dados = standard(valor)
            pessoas = validPess
            valor = dados
            
        elif tipo == '2':
            tipo = 'luxo'
            pessoas = input("Quantidade de pessoas (de 1 a 8): ")
            validPess = validarPessoas(pessoas,tipo)
            valor = input("Valor da diária (acima de 1000): ")
            dados = luxo(valor)
            pessoas = validPess
            valor = dados
            
        elif tipo == '3':
            tipo = 'superluxo'
            pessoas = input("Quantidade de pessoas (de 1 a 15): ")
            validPess = validarPessoas(pessoas,tipo) 
            valor = input("Valor da diária (acima de 10000): ")
            dados = superluxo(valor)
            pessoas = validPess
            valor = dados

            
        tuplaDados = (tipo,pessoas,valor)
        apartamento[codigo] = tuplaDados

    print()
    print()


def exibirApartamento(apartamento):
    print()
    print()
    print("----------- Exibição de dados -----------")
    print()
    
    codigo = input("Código (apenas numeros (xxxxx)): ")
    codigo = confirmacao(codigo)
    print()
    
    dados = []

    if validacao(apartamento,codigo):
        exibir = apartamento.get(codigo)
        dados.append(exibir)
            
        for indice in dados:
            print("Código: ", codigo)
            print("Tipo: ", indice[0])
            print("Quantidade de pessoas: ", indice[1])
            print("Valor da diária: ", indice[2])
            print()

    else:
        print("Apartamento não cadastrado!")
        cadastro = input("Deseja cadastrá-lo? (s/n): ")
        cadastro = cadastro.lower()
        cadastro = cadastro.replace(" ", "")
        print()

        while cadastro != "s" and cadastro != "n":
            input("Resposta inválida, <enter> para continuar")
            cadastro = input("Deseja cadastrá-lo? (s/n): ")
            cadastro = cadastro.lower()
            cadastro = cadastro.replace(" ", "")
            print()

        if cadastro == "s":
            inserirApartamento(apartamento)

    print()
    print()


         
def exibirTodos(apartamento):
    print()
    print()
    print("--------- Dados dos Apartamentos ---------")
    print()
    
    principal = []
    dados = []

    for elem in apartamento:
        dados.append(elem)
        dados.append(apartamento[elem])
        principal.append(dados)
        dados = []

    for elem in principal:
        print("Código: ",elem[0])
        print("Tipo: ",elem[1][0])
        print("Quantidade de pessoas: ",elem[1][1])
        print("Valor da diária: ",elem[1][2])
        print()
        
    print()
    print()


def alterar(apartamento):
    print()
    print()
    print("---------- Alteração de dados -----------")
    print()
    
    codigo = input("Código (apenas numeros (xxxxx)): ")
    validacaoCodigo(codigo)
    codigo = confirmacao(codigo)
    print()

    if validacao(apartamento,codigo):
        apart = apartamento.get(codigo)
        dados = list(apart)
        continuar = 's'

        while continuar != 'n':
            print("1 - Código")
            print("2 - Tipo")
            print("3 - Quantidade de pessoas")
            print("4 - Valor da diária")
            print()
            mudar = input("Qual dado você deseja alterar? (1, 2, 3 ou 4): ")

            if mudar == '1':
                codigoN = input("Código (apenas numeros (xxxxx)): ")
                codigoN = validacaoCodigo(codigoN)
                codigoNovo = confirmacao(codigoN)
                print()
                if validacao(apartamento,codigoNovo):
                    input("Código já cadastradado <enter> para continuar")
               
                else:
                    new = apartamento.get(codigo)
                    apartamento [codigoNovo] = new
                    del apartamento[codigo]
                    codigo = codigoNovo
            
            elif mudar == '2':
                tipo = input("Tipo (1-standard, 2-luxo, 3-superluxo): ")

                while tipo != '1' and tipo != '2' and tipo != '3':
                    input("Opção inválida, <enter> para continuar")
                    tipo = input("Tipo (1-standard, 2-luxo, 3-superluxo): ")


                if tipo == '1':
                    tipo = 'standard'

                    if tipo != dados[0]:
                        d = int(dados[1])
                        v = float(dados[2])
                        
                        if d > 4:
                            pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                            validPess = validarPessoas(pessoas,tipo)
                                
                            while validPess < 1 or validPess > 4:
                                input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                                pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                                validPess = validarPessoas(pessoas,tipo)
                                
                            if v < 100:
                                valor = input("Valor da diária (acima de 100): ")
                                v = standard(valor)

                                remover = dados[2]
                                dados.remove(remover)
                                dados.insert(2,v)

                            remover = dados[1]
                            dados.remove(remover)
                            dados.insert(1,validPess)


                if tipo == '2':
                    tipo = 'luxo'

                    if tipo != dados[0]:
                        d = int(dados[1])
                        v = float(dados[2])
                        
                        if d > 8:
                            pessoas = input("Quantidade de pessoas (de 1 a 8): ")
                            validPess = validarPessoas(pessoas,tipo)


                            while validPess < 1 or validPess > 8:
                                input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                                pessoas = input("Quantidade de pessoas (de 1 a 8): ")
                                numero = pessoas.isdigit()
                                validPess = validarPessoas(pessoas,tipo)
                                

                            remover = dados[1]
                            dados.remove(remover)
                            dados.insert(1,pessoas)
                            
                        if v < 1000:
                            valor = input("Valor da diária (acima de 1000): ")
                            v = luxo(valor)
                          
                            remover = dados[2]
                            dados.remove(remover)
                            dados.insert(2,valor)


                if tipo == '3':
                    tipo = 'superluxo'

                    if tipo != dados[0]:
                        d = int(dados[1])
                        v = float(dados[2])
                        
                        if d > 4:
                            pessoas = input("Quantidade de pessoas (de 1 a 15): ")
                            validPess = validarPessoas(pessoas,tipo)
                            
                            while validPess < 1 or validPess > 15:
                                input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                                pessoas = input("Quantidade de pessoas (de 1 a 15): ")
                                validPess = validarPessoas(pessoas,tipo)
                                
                            remover = dados[1]
                            dados.remove(remover)
                            dados.insert(1,pessoas)
                            
                        if v < 10000:
                            valor = input("Valor da diária (acima de 10000): ")
                            v = superluxo(valor)

                            remover = dados[2]
                            dados.remove(remover)
                            dados.insert(2,valor)

                        remover = dados[0]
                        dados.remove(remover)
                        dados.insert(0,tipo)
                        
                print()

            elif mudar == '3':
                
                if dados[0] == 'standard':
                    tipo = "standard"
                    pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                    v = validarPessoas(pessoas,dados[0])
                    while v < 1 or v > 4:
                        input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                        pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                        v = validarPessoas(pessoas,tipo)
                    
                    
                elif dados[0] == 'luxo':
                    tipo = "luxo"
                    pessoas = input("Quantidade de pessoas (de 1 a 8): ")
                    v = validarPessoas(pessoas,dados[0])
                    while v < 1 or v > 4:
                        input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                        pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                        v = validarPessoas(pessoas,tipo)
                    
                elif dados[0] == 'superluxo':
                    tipo = "superluxo"
                    pessoas = input("Quantidade de pessoas (de 1 a 15): ")
                    v = validarPessoas(pessoas,dados[0])
                    while v < 1 or v > 4:
                        input("Quantidade de pessoas inválida para esse tipo de apartamento!")
                        pessoas = input("Quantidade de pessoas (de 1 a 4): ")
                        v = validarPessoas(pessoas,tipo)
                    
            

                remover = dados[1]
                dados.remove(remover)
                dados.insert(1,v)
                print()

                
            elif mudar == '4':
                if dados[0] == 'standard':
                    valor = input("Valor da diária (acima de 100): ")
                    v = standard(valor)

                if dados[0] == 'luxo':
                    valor = input("Valor da diária (acima de 1000): ")
                    v = luxo(valor)


                if dados[0] == 'superluxo':
                    valor = input("Valor da diária (acima de 10000): ")
                    v = superluxo(valor)
                        
                
                remover = dados[2]
                dados.remove(remover)
                dados.insert(2,v)
                print()

            continuar = input("Deseja alterar mais algum dado? (s/n): ")
            continuar = continuar.lower()
            continuar = continuar.replace(" ", "")
            
            print()

        tupla = tuple(dados)
        apartamento[codigo] = tupla

    else:
        input("Apartamento não cadastrado, <enter> para continuar")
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
            inserirApartamento(apartamento)

    print()
    print()



def excluir(apartamento):
    print()
    print()
    print("----------- Exclusão de dados -----------")
    print()
    
    codigo = input("Código (apenas numeros (xxxxx)): ")
    codigo = confirmacao(codigo)
    print()
        
    if validacao(apartamento,codigo):
        apart = apartamento.get(codigo)
        dados = list(apart)

        conf = input("Tem certeze que deseja excluir os dados? (s/n): ")
        conf = conf.lower()
        conf = conf.replace(" ", "")
        
        while conf != "s" and conf != "n":
            input("Resposta inválida, <enter> para continuar")
            print()
            conf = input("Tem certeze que deseja excluir os dados? (s/n): ")
            conf = conf.lower()
            conf = conf.replace(" ", "")

        if conf == "s":
            del apartamento[codigo]
            print("Dados excluidos com sucesso!")

        else:
            print()
            conf = input("Deseja excluir os dados de outro apartamento ou voltar ao menu de opções? (1-excluir / 2-menu): ")

            while conf != '1' and conf != '2':
                input("Resposta inválida, <enter> para continuar")
                print()
                conf = input("Deseja excluir os dados de outro apartamento ou voltar ao menu de opções? (1-excluir / 2-menu): ")

            if conf == '1':
                excluir(apartamento)

    else:
        print("Apartamento não cadastrado!")

    print()
    print()

if "apartamento" not in globals():
    apartamento = {}

def submenuApartamentos(apartamento):

    def verificarOpcao(opcao):
        while opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5' and opcao != '6':
            input("Opção inválida, <enter> para continuar")
            opcao = input("Digite uma opção: ")
            opcao = opcao.replace(" ","")
        return opcao

    print()
    print("----------- Submenu apartamentos -----------")
    print()
    print("1 - Inserir apartamento")
    print("2 - Exibir dados de um apartamento")
    print("3 - Exibir todos os apartamentos")
    print("4 - Alterar dados de um apartamento")
    print("5 - Excluir todos os dados de um apartamento")
    print("6 - Voltar ao programa principal")
    print()

    opcao = input("Digite uma opção: ")
    opcao = opcao.replace(" ", "")
    opcao = verificarOpcao(opcao)

    while opcao != '6':
        if opcao == '1':
            inserirApartamento(apartamento)

        elif opcao == '2':
            exibirApartamento(apartamento)

        elif opcao == '3':
            exibirTodos(apartamento)

        elif opcao == '4':
            alterar(apartamento)

        elif opcao == '5':
            excluir(apartamento)

        print()
        print("----------- Submenu apartamentos -----------")
        print()
        print("1 - Inserir apartamento")
        print("2 - Exibir dados de um apartamento")
        print("3 - Exibir todos os apartamentos")
        print("4 - Alterar dados de um apartamento")
        print("5 - Excluir todos os dados de um apartamento")
        print("6 - Voltar ao programa principal")
        print()

        opcao = input("Digite uma opção: ")
        opcao = verificarOpcao(opcao)
        opcao = opcao.replace(" ", "")

        
