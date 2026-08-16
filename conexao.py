import sqlite3

def conectar():
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    return conn, cursor