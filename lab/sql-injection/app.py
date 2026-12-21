"""Laboratório local de SQL Injection: demonstra falha e correção com SQLite.

Somente dados sintéticos em banco em memória. Não conecta à rede nem a serviços externos.
"""
import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
    )
    connection.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("alice", "demo-pass"), ("bob", "another-demo-pass")],
    )
    return connection


def insecure_authenticate(connection, username, password):
    """VULNERÁVEL: entrada é interpolada diretamente na instrução SQL."""
    query = (
        "SELECT username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone()


def secure_authenticate(connection, username, password):
    """CORRETO: valores são vinculados separadamente ao comando SQL."""
    query = "SELECT username FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchone()


def main():
    connection = create_database()
    try:
        username = "alice' --"
        password = "wrong-password"

        print("Entrada de demonstração:", repr(username))
        print("Autenticação vulnerável:", insecure_authenticate(connection, username, password))
        print("Autenticação parametrizada:", secure_authenticate(connection, username, password))
    finally:
        connection.close()


if __name__ == "__main__":
    main()
