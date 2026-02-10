import sqlite3
import bcrypt

# 1. Inicialização do Banco de Dados (O Cofre Corporativo)
def init_db():
    conn = sqlite3.connect('empresa_segura.db')
    cursor = conn.cursor()
    # Criamos a tabela com foco em Segurança e Confidencialidade
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash BLOB NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# 2. Função de Cadastro (Garantindo a Proteção na Origem)
def cadastrar_usuario(usuario, senha):
    conn = sqlite3.connect('empresa_segura.db')
    cursor = conn.cursor()
    
    # O Bcrypt gera o Salt automaticamente e cria o Hash
    # Isso protege contra ataques de dicionário e Rainbow Tables
    salt = bcrypt.gensalt()
    hash_senha = bcrypt.hashpw(senha.encode('utf-8'), salt)
    
    try:
        cursor.execute('INSERT INTO usuarios (username, password_hash) VALUES (?, ?)', 
                       (usuario, hash_senha))
        conn.commit()
        print(f"\n✅ Usuário '{usuario}' cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print(f"\n❌ Erro: O usuário '{usuario}' já existe no sistema.")
    finally:
        conn.close()

# 3. Função de Login (Autenticação Segura)
def verificar_login(usuario, senha_digitada):
    conn = sqlite3.connect('empresa_segura.db')
    cursor = conn.cursor()
    
    # Buscamos o hash binário (BLOB) no banco de dados
    cursor.execute('SELECT password_hash FROM usuarios WHERE username = ?', (usuario,))
    resultado = cursor.fetchone()
    conn.close()
    
    if resultado:
        hash_salvo = resultado[0]
        # O checkpw compara a senha digitada com o hash salvo usando o salt embutido
        if bcrypt.checkpw(senha_digitada.encode('utf-8'), hash_salvo):
            print(f"\n✅ Acesso concedido! Bem-vindo, {usuario}.")
            return True
        else:
            print("\n❌ Senha incorreta. Acesso negado.")
    else:
        print("\n❌ Usuário não encontrado.")
    
    return False

# 4. Interface de Teste (Menu Simples)
if __name__ == "__main__":
    init_db()
    
    print("--- SISTEMA DE AUTENTICAÇÃO SEGURA (PROJETO MÉDIO) ---")
    print("1. Cadastrar novo funcionário")
    print("2. Fazer Login")
    
    opcao = input("\nEscolha uma opção: ")
    
    if opcao == "1":
        user = input("Digite o novo usuário: ")
        pw = input("Digite a senha: ")
        cadastrar_usuario(user, pw)
    elif opcao == "2":
        user = input("Usuário: ")
        pw = input("Senha: ")
        verificar_login(user, pw)
    else:
        print("Opção inválida.")
