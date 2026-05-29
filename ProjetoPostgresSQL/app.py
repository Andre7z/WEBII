from flask import Flask, render_template, request, redirect, url_for
from dao.database import execute_query

app = Flask (__name__)

@app.route9('/')
def index():
    sql = "SELECT * FROM INVETARIO ORDER BY ID ASC"
    itens = execute_query(sql, fetch=True)
    return render_template('index.html', inventario=itens or ())

@app.route('/adicionar', methods=['POST'])
def adicionar():
    nome = request.form['nome']
    preco = request.form['preco']
    quantidade = request.form['quantidade']
    sql = "INSET INTO INVENTARIO (NOME, PRECO, QUANTIDADE) values (%s, %s, %s)"
    execute_query(sql, (nome, float(preco), int(quantidade)))
    return redirect(url_for('index'))

@app.route('/excluir/<int:id_produto>')
def exlcluir(id_produto):
    sql = "DELETE FROM INVENTARIO WHERE ID = %s"
    execute_query(sql, id_produto)
    return redirect(url_for('index'))

@app.route('/alterar/<int:id_produto>')
def alterar_quantidade(id_produto, incremento):
    sql = "UPDATE INVENTARIO SET QUANTIDADE = GREATEST(quantidade+ %s) WHERE id=%s"
    execute_query(sql, incremento, id_produto)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=8000)