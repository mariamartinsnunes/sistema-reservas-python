# 🏨 Sistema de Gerenciamento de Reservas

> Projeto final desenvolvido em **Python** para gerenciar o cadastro de **clientes**, **apartamentos** e **reservas**, com geração de relatórios por período e persistência de dados em arquivos.

![Python](https://img.shields.io/badge/Python-4A6FA5?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-6B8EBE?style=for-the-badge&logo=json&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-Terminal_(CLI)-5D7EA3?style=for-the-badge)

---

## 🎯 Sobre o projeto

Desenvolvido como trabalho final da disciplina de Python no **IFSP**, o sistema consolida na prática os principais conceitos da linguagem:

- **Estruturas de dados:** dicionários, tuplas e listas para organização dos registros.
- **Modularização:** separação das responsabilidades em módulos independentes.
- **Validações robustas:** CPF, telefone com DDD, datas válidas (incluindo anos bissextos), verificação de maioridade (18+) e regras de capacidade/diária por categoria.
- **Persistência de dados:** salvamento e carregamento automático em arquivos **JSON** (`clientes.json`, `apartamentos.json`, `reservas.json`) e exportação em **TXT** (`dados.txt`) para geração de relatórios.

---

## ✨ Funcionalidades

### 👤 Clientes (`clientes.py`)
- Cadastro, consulta individual, listagem completa, alteração e exclusão (CRUD).
- Validação e formatação automática de **CPF** (`000.000.000-00`), **telefone** (`(00)00000-0000`) e **data de nascimento**.
- Verificação de **maioridade** (apenas maiores de 18 anos).

### 🛏️ Apartamentos (`apartamentos.py`)
- CRUD completo identificado por código único (`000-00`).
- Três categorias com regras próprias de **capacidade** e **valor mínimo da diária**:
  - **Standard:** 1 a 4 pessoas · diária a partir de R$ 100
  - **Luxo:** 1 a 8 pessoas · diária a partir de R$ 1.000
  - **Superluxo:** 1 a 15 pessoas · diária a partir de R$ 10.000

### 📅 Reservas (`Reserva.py`)
- CRUD vinculando **CPF do cliente** + **código do apartamento** (chave em tupla).
- Validação de datas de entrada e saída (impede saída anterior à entrada).
- Registro dos nomes dos ocupantes respeitando a capacidade do apartamento.

### 📊 Relatórios (`Relatorio.py`)
- Filtro de reservas por intervalo de datas a partir do arquivo `dados.txt`.
- Exibição formatada com período, ocupantes, CPF e código do apartamento.

---

## 📂 Estrutura do repositório

```text
ProjetoFinal__Python/
├── menu.py             # Menu principal e integração dos módulos
├── clientes.py         # CRUD e validações de clientes
├── apartamentos.py     # CRUD e regras de categoria de apartamentos
├── Reserva.py          # CRUD e validações de reservas
├── Relatorio.py        # Geração de relatórios por período
├── dados.py            # Carregamento e salvamento em JSON
├── clientes.json       # Base de dados de clientes
├── apartamentos.json   # Base de dados de apartamentos
├── reservas.json       # Base de dados de reservas
└── dados.txt           # Registro de reservas para relatórios
```

---

## 🚀 Como Executar

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone o repositório:
   ```bash
   git clone [https://github.com/mariamartinsnunes/ProjetoFinal__Python.git](https://github.com/mariamartinsnunes/ProjetoFinal__Python.git)
   ```
3. Entre na pasta do projeto:
   ```bash
   cd ProjetoFinal__Python
   ```
4. Execute o menu principal no terminal:
   ```bash
   python menu.py
   ```
   *(ou `python3 menu.py`, dependendo do seu sistema)*

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3 (bibliotecas padrão)
- **Persistência:** Arquivos JSON e TXT
- **Interface:** Terminal (CLI)

---

## 👥 Desenvolvimento

- **Maria Luiza Martins Nunes** · [GitHub](https://github.com/mariamartinsnunes)
- **Hyago dos Santos Souza**

---

<div align="center">
  Desenvolvido como projeto final da disciplina de Python · IFSP
</div>
