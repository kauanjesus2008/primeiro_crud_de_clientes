# Sistema de Cadastro de Clientes

Aplicação web CRUD desenvolvida com **Python**, **Flask** e **SQLite3** para gerenciamento e cadastro de clientes.

## Funcionalidades

- **Cadastrar (Create):** Adiciona novos clientes ao banco de dados.
- **Listar (Read):** Exibe todos os clientes cadastrados na interface.
- **Editar (Update):** Permite atualizar os dados de um cliente existente.
- **Excluir (Delete):** Remove registros de clientes do banco de dados.

## Tecnologias Utilizadas

- **Python 3**
- **Flask** (framework web e renderização de templates com Jinja2)
- **SQLite3** (banco de dados relacional embutido)
- **HTML5**

## Estrutura do Projeto

```text
├── templates/           # Páginas HTML (Jinja2)
├── database.py          # Configuração e conexão com o banco SQLite3
├── main.py              # Arquivo principal da aplicação e rotas Flask
├── requirements.txt     # Dependências do projeto
└── .gitignore           # Arquivos ignorados pelo Git
```

## Como Executar Localmente

### 1. Clone o repositório
```bash
git clone https://github.com
cd primeiro_crud_de_clientes
```


### 2. Crie e ative o ambiente virtual (`.venv`)

**No Windows (PowerShell ou CMD):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**No Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Execute a aplicação
```bash
python main.py
```
> *Nota: O arquivo `banco.db` será criado automaticamente na primeira execução.*

Acesse no navegador: `http://127.0.0.1:5000`
