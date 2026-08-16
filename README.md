# Caixa Eletrônico Python

Sistema de caixa eletrônico desenvolvido em Python utilizando SQLite para armazenamento dos dados dos usuários.

O projeto foi desenvolvido como prática de programação, integração com banco de dados e organização de um sistema em diferentes arquivos.

## Funcionalidades

### Gerenciamento de usuários

* Cadastrar usuários.
* Realizar login.
* Alterar nome de usuário.
* Alterar senha.
* Excluir usuários.
* Listar usuários cadastrados.
* Consultar saldo.

### Operações bancárias

* Realizar depósitos.
* Realizar saques.
* Verificar saldo.
* Impedir saques com valor superior ao saldo disponível.

## Estrutura do projeto

```text
caixa-eletronico-python/
├── caixa_eletronico.py
├── cadastro.py
├── conexao.py
├── README.md
└── .gitignore
```

### `caixa_eletronico.py`

Responsável pelas operações do caixa eletrônico, incluindo:

* Login do usuário.
* Saque.
* Depósito.
* Consulta de saldo.
* Encerramento da sessão.

### `cadastro.py`

Responsável pelo gerenciamento dos usuários:

* Cadastro.
* Login.
* Alteração de usuário.
* Alteração de senha.
* Exclusão.
* Listagem de usuários.
* Consulta de saldo.

### `conexao.py`

Responsável por estabelecer a conexão com o banco de dados SQLite.

### `usuarios.db`

Banco de dados SQLite utilizado pelo sistema.

O arquivo é criado automaticamente pelo programa e não deve ser enviado ao repositório, pois pode conter dados cadastrados durante os testes.

## Tecnologias

* Python 3
* SQLite
* Biblioteca `sqlite3`

## Requisitos

O projeto utiliza apenas bibliotecas que já fazem parte da instalação padrão do Python.

Não é necessário instalar bibliotecas externas.

## Como executar

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd caixa-eletronico-python
```

Execute o sistema de cadastro:

```bash
python cadastro.py
```

O sistema criará automaticamente o banco de dados `usuarios.db` caso ele ainda não exista.

Para utilizar as operações do caixa eletrônico:

```bash
python caixa_eletronico.py
```

## Banco de dados

O projeto utiliza SQLite para armazenar os dados dos usuários.

A tabela `usuarios` possui os seguintes campos:

| Campo     | Tipo    | Descrição                |
| --------- | ------- | ------------------------ |
| `id`      | INTEGER | Identificador do usuário |
| `usuario` | TEXT    | Nome do usuário          |
| `senha`   | TEXT    | Senha cadastrada         |
| `saldo`   | REAL    | Saldo da conta           |

## Objetivo

Este projeto foi desenvolvido para praticar conceitos de:

* Python.
* Funções.
* Estruturas condicionais.
* Estruturas de repetição.
* Entrada e saída de dados.
* Programação modular.
* Banco de dados SQLite.
* Operações CRUD.
* Consultas SQL.
* Manipulação de dados persistentes.

## Observação

Este projeto possui finalidade educacional. As senhas são armazenadas diretamente no banco de dados e o sistema não possui os mecanismos de segurança necessários para utilização em um ambiente bancário real.
