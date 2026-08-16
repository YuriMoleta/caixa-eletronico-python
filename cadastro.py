from conexao import conectar

conn, cursor = conectar()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    senha TEXT NOT NULL,
    saldo REAL DEFAULT 0
)
""")
conn.commit()


def cadastrar():
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    cursor.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", (usuario, senha))
    conn.commit()
    print("Usuário cadastrado com sucesso!\n")


def login():
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    cursor.execute("SELECT * FROM usuarios WHERE usuario=? AND senha=?", (usuario, senha))
    resultado = cursor.fetchone()

    if resultado:
        print("Login bem-sucedido!\n")
    else:
        print("Usuário ou senha incorretos!\n")


def alterar():
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha atual: ")

    cursor.execute("SELECT * FROM usuarios WHERE usuario=? AND senha=?", (usuario, senha))
    resultado = cursor.fetchone()

    if resultado:
        print("1 - Alterar nome de usuário")
        print("2 - Alterar senha")
        opcao = input("Escolha: ")

        if opcao == "1":
            novo_usuario = input("Novo nome de usuário: ")
            cursor.execute("UPDATE usuarios SET usuario=? WHERE usuario=?", (novo_usuario, usuario))
            conn.commit()
            print("Usuário alterado com sucesso!\n")

        elif opcao == "2":
            nova_senha = input("Nova senha: ")
            cursor.execute("UPDATE usuarios SET senha=? WHERE usuario=?", (nova_senha, usuario))
            conn.commit()
            print("Senha alterada com sucesso!\n")

        else:
            print("Opção inválida!\n")
    else:
        print("Credenciais incorretas!\n")


def excluir():
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    cursor.execute("SELECT * FROM usuarios WHERE usuario=? AND senha=?", (usuario, senha))
    resultado = cursor.fetchone()

    if resultado:
        confirmacao = input("Tem certeza que deseja excluir? (s/n): ").lower()

        if confirmacao == "s":
            cursor.execute("DELETE FROM usuarios WHERE usuario=?", (usuario,))
            conn.commit()
            print("Usuário excluído com sucesso!\n")
        else:
            print("Operação cancelada.\n")
    else:
        print("Credenciais incorretas!\n")

def listar_usuarios():
    cursor.execute("SELECT usuario FROM usuarios")
    usuarios = cursor.fetchall()

    if usuarios:
        print("\n--- Usuários cadastrados ---")
        for u in usuarios:
            print(f"- {u[0]}")
        print()
    else:
        print("Nenhum usuário cadastrado.\n")

def ver_saldo():
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    cursor.execute("SELECT saldo FROM usuarios WHERE usuario=? AND senha=?", (usuario,senha))
    resultado = cursor.fetchone()

    if resultado:
        print(f"Saldo: R${resultado[0]:.2f}\n")
    else:
        print("Credenciais incorretas!\n")


while True:
    print("1 - Cadastrar")
    print("2 - Login")
    print("3 - Alterar usuário/senha")
    print("4 - Excluir usuário")
    print("5 - Listar usuários")
    print("6 - Ver Saldo")
    print("7 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        login()
    elif opcao == "3":
        alterar()
    elif opcao == "4":
        excluir()
    elif opcao == "5":
        listar_usuarios()
    elif opcao == "6":
        ver_saldo()
    elif opcao == "7":
        break
    else:
        print("Opção inválida!\n")

conn.close()