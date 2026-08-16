from conexao import conectar

conn, cursor = conectar()

usuario = input("Usuário: ")
senha = input("Senha: ")

cursor.execute("SELECT saldo FROM usuarios WHERE usuario=? AND senha=?", (usuario, senha))
resultado = cursor.fetchone()

if not resultado:
    print("Login inválido!")
else:
    valor_armazenado = resultado[0]

    def depositar(valor):
        deposito = float(input("Insira o valor que deseja depositar R$: "))
        novo_valor = valor + deposito

        cursor.execute("UPDATE usuarios SET saldo=? WHERE usuario=?", (novo_valor, usuario))
        conn.commit()

        return novo_valor

    def sacar(valor):
        saque = float(input("Insira o valor que deseja sacar R$: "))

        if saque > valor:
            print("O dinheiro na conta não é suficiente!")
            return valor
        else:
            novo_valor = valor - saque

            cursor.execute("UPDATE usuarios SET saldo=? WHERE usuario=?", (novo_valor, usuario))
            conn.commit()

            return novo_valor

    def ver_saldo(valor):
        print(f"Seu saldo é R$: {valor:.2f}")

    while True:
        print("""
**************************************************************   
*********************Caixa Eletrônico************************* 
************************************************************** 
""")

        opcao = input("""
1) Sacar
2) Depositar
3) Ver saldo
4) Sair
Escolha uma opção: """)

        if opcao == "1":
            valor_armazenado = sacar(valor_armazenado)

        elif opcao == "2":
            valor_armazenado = depositar(valor_armazenado)

        elif opcao == "3":
            ver_saldo(valor_armazenado)

        elif opcao == "4":
            break

        else:
            print("Opção inválida!")

conn.close()