
import sqlite3

# Banco de dados temporário, apenas para demonstração.
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT
)
""")

cursor.execute(
    "INSERT INTO usuarios (username, password) VALUES (?, ?)",
    ("admin", "senha123"),
)

print("=== LOGIN DE LABORATÓRIO ===")

usuario = input("Usuário: ")
senha = input("Senha: ")

consulta = """
    SELECT * FROM usuarios
    WHERE username = ? AND password = ?
"""

cursor.execute(consulta, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha inválidos.")

conexao.close()

