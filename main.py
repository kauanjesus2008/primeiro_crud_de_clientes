from flask import Flask, render_template, request, redirect, url_for

from database import (
    criar_tabela,
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente_por_id,
    atualizar_cliente,
    excluir_cliente
)

app = Flask(__name__)

criar_tabela()



@app.route('/')
def inicio():
    return 'Olá, meu CRUD!'


@app.route('/clientes/')
def pagina_clientes():
    clientes = listar_clientes()

    return render_template('clientes.html', clientes=clientes)


@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']

        cadastrar_cliente(nome, email)

        return redirect(url_for('pagina_clientes'))

    return render_template('cadastrar.html')


@app.route('/editar/<int:cliente_id>', methods=['GET', 'POST'])
def editar(cliente_id):

    cliente = buscar_cliente_por_id(cliente_id)

    if cliente is None:
        return 'Cliente não encontrado', 404

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']

        atualizar_cliente(cliente_id, nome, email)

        return redirect(url_for('pagina_clientes'))

    return render_template('editar.html', cliente=cliente)


@app.route('/excluir/<int:cliente_id>', methods=['POST'])
def excluir(cliente_id):

    excluir_cliente(cliente_id)

    return redirect(url_for('pagina_clientes'))


if __name__ == '__main__':
    app.run(debug=True)

