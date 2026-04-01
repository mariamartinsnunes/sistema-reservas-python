import json
import os

def salvar_dados(clientes, apartamentos, reservas):
    with open("clientes.json", "w") as f:
        json.dump(clientes, f, indent=4)

    with open("apartamentos.json", "w") as f:
        json.dump(apartamentos, f, indent=4)

    reservas_convertidas = {f"{k[0]}|{k[1]}": v for k, v in reservas.items()}
    with open("reservas.json", "w") as f:
        json.dump(reservas_convertidas, f, indent=4)



def carregar_dados():
    clientes, apartamentos, reservas = {}, {}, {}

    if os.path.exists("clientes.json"):
        with open("clientes.json", "r") as f:
            clientes = json.load(f)
    
    if os.path.exists("apartamentos.json"):
        with open("apartamentos.json", "r") as f:
            apartamentos = json.load(f)
    
    if os.path.exists("reservas.json"):
        with open("reservas.json", "r") as f:
            reservas = json.load(f)

    return clientes, apartamentos, reservas


