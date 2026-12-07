

import sqlite3


def conectar_banco():
    conexao = sqlite3.connect('banco.db')
    return conexao


def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')

    conexao.commit()
    conexao.close()


def cadastrar_cliente(nome, email):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        'INSERT INTO clientes (nome, email) VALUES (?, ?)',
        (nome, email)
    )

    conexao.commit()
    conexao.close()


def listar_clientes():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    clientes = cursor.execute(
        'SELECT * FROM clientes'
    ).fetchall()

    conexao.close()
    return clientes


def buscar_cliente_por_id(cliente_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cliente = cursor.execute(
        'SELECT * FROM clientes WHERE id = ?',
        (cliente_id,)
    ).fetchone()

    conexao.close()
    return cliente


def atualizar_cliente(cliente_id, nome, email):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        'UPDATE clientes SET nome = ?, email = ? WHERE id = ?',
        (nome, email, cliente_id)
    )

    conexao.commit()
    conexao.close()


def excluir_cliente(cliente_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        'DELETE FROM clientes WHERE id = ?',
        (cliente_id,)
    )

    conexao.commit()
    conexao.close()
