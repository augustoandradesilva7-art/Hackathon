import sqlite3

conexao = sqlite3.connect("logs.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    script TEXT,
    status TEXT,
    data_hora TEXT
)
""")

conexao.commit()
conexao.close()