from Reserva import*

def existe_arquivo(arquivo):
 import os
 if os.path.exists(arquivo):
     return True
 else:
     return False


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
        if mm == m:
            if dd < d:
                return False

    return True

def comparar(dataEntrada, dataSaida,entradaF,saidaF):
    dE = int(dataEntrada[:2])
    mE = int(dataEntrada[3:5])
    aE = int(dataEntrada[6:])
    
    dEF = int(entradaF[:2])
    mEF = int(entradaF[3:5])
    aEF = int(entradaF[6:])
    
    dSF = int(saidaF[:2])
    mSF = int(saidaF[3:5])
    aSF = int(saidaF[6:])

    dS = int(dataSaida[:2])
    mS = int(dataSaida[3:5])
    aS = int(dataSaida[6:])

    if aEF < aE:
        return False
    elif aEF == aE:
        if mEF < mE:
            return False
        if mE == mEF:
            if dEF < dE:
                return False
        if aSF == aS:
            if mSF > mS:
                return False
            if mS == mSF:
                if dSF > dS:
                    return False
    
    elif aEF > aE and aSF < aS:
        return True
    else:
        return False
    valida = True
    return valida
        
    

def relatorio():
    if existe_arquivo("dados.txt"):
        arq = open("dados.txt","r")
        dados = arq.readlines()
        entrada = input("Digite a primeira data(números separados por espaço(xx xx xxxx)): ")
        n = "Digite a primeira data"
        entrada = formatarData(entrada,n)
    
    
        saida = input("Digite a segunda data(números separados por espaço(xx xx xxxx)): ")
        n = "Digite a segunda data"
        saida = formatarData(saida,n)

        while saidaData(entrada,saida) == False:
            print()
            input("Data inválida <enter> para continuar")
            
            saida = input("Digite a segunda data(números separados por espaço(xx xx xxxx)): ")
            n = "Digite a segunda data"
            saida = formatarData(saida,n)
       
        for elem in dados:
            elem = elem[:-1]
            listaDados = elem.split(";")
            CpfCod = listaDados[0]
            nomes = listaDados[3]
            datas = [listaDados[1]]
            datas.append(listaDados[2])
            cpfCodL = CpfCod.split("*")
            nomesL = nomes.split("@")
            data1 = datas[0]
            data2 = datas[1]
            cpf = cpfCodL[0]
            cod = cpfCodL[1]
            rela = []
            if comparar(entrada,saida,data1,data2):
                print()
                print("Data de entrada:",entrada," ",end = "")
                print("Data de saída:",saida," ",end = "")
                print()
                print("Ocupantes: ",end = "")
                removV = len(nomesL)
                ultimo = nomesL[removV - 1]
                for i in nomesL:
                    if i == ultimo:
                        print(i)
                    else:
                        print(i,", ", end = "" )
                print("CPF:",cpf,"  ","Código do Apartamento:",cod)
                print()
    else:
        input("Não há nenhuma reserva no banco de dados <enter para continuar>")
        
