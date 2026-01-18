import mysql.connector
import getpass


def conectar_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",        
        password="",         
        database="pessoais"
    )


def cadastrar_usuario():
    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")
    senha = getpass.getpass("Crie uma senha: ")

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)", (nome, email, senha))
    conexao.commit()
    conexao.close()
    print(" Usuário cadastrado com sucesso!")


def login():
    email = input("E-mail: ")
    senha = getpass.getpass("Senha: ")

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE email = %s AND senha = %s", (email, senha))
    usuario = cursor.fetchone()
    conexao.close()

    if usuario:
        print(f"\nBem-vindo, {usuario['nome']}!\n")
        menu_principal(usuario['id'])
    else:
        print(" Usuário ou senha incorretos.")


def adicionar_dinheiro(usuario_id):
    valor = float(input("Digite o valor do depósito: R$ "))
    descricao = input("Descrição do depósito: ")

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO transacoes (usuario_id, tipo, valor, descricao) VALUES (%s, %s, %s, %s)",
        (usuario_id, "Depósito", valor, descricao)
    )
    conexao.commit()
    conexao.close()
    print(f" Depósito no valor de R$ {valor:.2f} adicionado com sucesso!")


def adicionar_despesa(usuario_id):
    valor = float(input("Digite o valor da despesa: R$ "))
    descricao = input("Descrição da despesa: ")

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO transacoes (usuario_id, tipo, valor, descricao) VALUES (%s, %s, %s, %s)",
        (usuario_id, "Despesa", valor, descricao)
    )
    conexao.commit()
    conexao.close()
    print(f" Despesa de R$ {valor:.2f} adicionada com sucesso!")

def verificar_saldo(usuario_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT SUM(CASE WHEN tipo = 'Depósito' THEN valor ELSE -valor END) FROM transacoes WHERE usuario_id = %s",
        (usuario_id,)
    )
    saldo = cursor.fetchone()[0] or 0
    conexao.close()
    print(f" Seu saldo atual é de: R$ {saldo:.2f}")

def ver_transacoes(usuario_id):
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM transacoes WHERE usuario_id = %s ORDER BY data DESC", (usuario_id,))
    transacoes = cursor.fetchall()
    conexao.close()

    if not transacoes:
        print("Nenhuma transação foi realizada até o momento.")
    else:
        print("\n Todas as Transações realizadas:")
        for t in transacoes:
            print(f"[{t['data']:%d/%m/%Y %H:%M}] {t['tipo']}: R$ {t['valor']:.2f} - {t['descricao']}")

def menu_principal(usuario_id):
    while True:
        print("\n GERENCIADOR FINANCEIRO PESSOAL ")
        print("1 - Adicionar Dinheiro")
        print("2 - Adicionar Despesa")
        print("3 - Verificar Saldo da conta")
        print("4 - Ver Transações realizadas")
        print("0 - Sair")

        opcao = input("Escolha uma opção abaixo: ")

        if opcao == "1":
            adicionar_dinheiro(usuario_id)
        elif opcao == "2":
            adicionar_despesa(usuario_id)
        elif opcao == "3":
            verificar_saldo(usuario_id)
        elif opcao == "4":
            ver_transacoes(usuario_id)
        elif opcao == "0":
            print(" Sessão encerrada.")
            break
        else:
            print("Opção inválida!")

def menu_inicial():
    while True:
        print("\nLOGIN OU CADASTRO DE USUARIO")
        print("1 - Fazer login")
        print("2 - Nao tem cadastro? Cadastre agora um usuario")
        print("0 - Sair")
        escolha = input("Escolha: ")

        if escolha == "1":
            login()
        elif escolha == "2":
            cadastrar_usuario()
        elif escolha == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida!")


menu_inicial()
