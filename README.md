# 👥 Employee Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-02569B?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## 📖 Sobre o projeto

O Employee Management System é uma aplicação desktop desenvolvida em Python, utilizando Flet para a interface gráfica e PostgreSQL para o armazenamento e gerenciamento de dados.

O sistema tem como objetivo facilitar o cadastro, a consulta e a remoção de funcionários por meio de uma interface simples e intuitiva.

O projeto foi desenvolvido com foco no aprimoramento dos conhecimentos em desenvolvimento back-end, banco de dados relacionais e integração entre interface gráfica e banco de dados.

## 🚀 Funcionalidades

- Cadastro de funcionários.
- Pesquisa de funcionários por nome, CPF, e-mail ou telefone.
- Visualização dos funcionários cadastrados.
- Exclusão de funcionários.
- Confirmação antes da exclusão.
- Integração com PostgreSQL.
- Gerenciamento de credenciais por variáveis de ambiente.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| Flet | Desenvolvimento da interface gráfica |
| PostgreSQL | Banco de dados relacional |
| SQL | Manipulação e consulta de dados |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Git | Controle de versão |

## 📸 Interface do sistema

### Cadastro de funcionários

![Cadastro](screenshots/Screenshot1.png)

### Pesquisa de funcionários

![Pesquisa](screenshots/Screenshot2.png)

## ⚙️ Como executar o projeto

### Pré-requisitos

- Python instalado.
- PostgreSQL instalado e configurado.
- Git instalado.

### 1. Clone o repositório

```bash
git clone https://github.com/EriqueDeSouza-ti/employee-management-system.git
cd employee-management-system
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

No Linux:

```bash
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados

Crie um banco de dados no PostgreSQL e configure as tabelas necessárias para o funcionamento da aplicação.

Crie um arquivo `.env` na raiz do projeto, utilizando o arquivo `.env.example` como referência.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_user
DB_PASSWORD=your_password
```

### 5. Execute a aplicação

```bash
python main.py
```

## 🔒 Segurança

As credenciais de acesso ao banco de dados são armazenadas em variáveis de ambiente.

O arquivo `.env` não é disponibilizado no repositório, evitando a exposição de informações sensíveis.

## 📚 Conhecimentos aplicados

Durante o desenvolvimento deste projeto, foram aplicados conhecimentos em:

- Programação orientada a objetos.
- Modularização de código.
- Separação entre interface e back-end.
- Bancos de dados relacionais.
- Consultas SQL.
- Operações de inserção, leitura e exclusão de registros.
- Integração entre Python e PostgreSQL.
- Manipulação e formatação de dados.
- Gerenciamento de variáveis de ambiente.

## 🔮 Melhorias futuras

- Edição de funcionários cadastrados.
- Sistema de autenticação.
- Controle de permissões de usuários.
- Exportação de relatórios.
- Implementação de testes automatizados.
- Paginação dos resultados de pesquisa.

## 👨‍💻 Autor

Desenvolvido por **Erique**.

Estudante de tecnologia com foco em desenvolvimento back-end, Python e bancos de dados.

[GitHub](https://github.com/EriqueDeSouza-ti)

---

Projeto desenvolvido para fins educacionais e aprimoramento profissional.