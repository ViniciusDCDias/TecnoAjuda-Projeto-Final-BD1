import pymysql
from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from dotenv import load_dotenv
import os

app = Flask(__name__)
load_dotenv()
app.secret_key = "senhaSecreta"

def conectar_banco():
    host=os.getenv("host")
    user=os.getenv("user")
    password=os.getenv("password")
    database=os.getenv("database")
    return pymysql.connect(
        host=host,
        user=user,
        password=password,
        port=3306,
        database=database,
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/usuario/criar", methods=["GET", "POST"])
def criarUser():
    if request.method == "POST":
        conexao = conectar_banco()
        with conexao.cursor() as cursor:
            nome = request.form.get('usu_nome')
            email = request.form.get('usu_email')
            senha = request.form.get('usu_senha')
            if not nome or not email or not senha:
                conexao.close()
                return render_template("criarUser.html", erro="Esta faltando campos para serem preenchidos")
            cursor.execute(
                "INSERT INTO usuarios (usu_nome, usu_email, usu_senha) VALUES (%s, %s, %s)",
                (nome, email, senha))
            conexao.commit()
        conexao.close()
        return redirect(url_for('loginUser'))
    return render_template("criarUser.html")

@app.route("/pedidos")
def pedidos():
    return render_template("pedidos.html")

@app.route("/pedido/criar", methods=["GET","POST"])
def criarPedido():
    return render_template("criarPedido.html")

@app.route("/login", methods=["GET","POST"])
def loginUser():
    if request.method == "POST":
        conexao = conectar_banco()
        with conexao.cursor() as cursor:
            email = request.form.get('email')
            senha = request.form.get('senha')
            if email is None or senha is None:
                return render_template('loginUser.html',erro="Erro, esta faltando email ou senha")
            cursor.execute(
                "select usu_id,usu_nome,usu_email from usuarios where usu_email = %s and usu_senha = %s",(email,senha)
            )
            dadosUser = cursor.fetchone()
            cursor.close()
            conexao.close()
            if dadosUser is None:
                return render_template('loginUser.html',erro="Usuario não cadastrado, verifique se os dados inseridos estão corretos")
        session["usu_id"] = dadosUser['usu_id']
        return redirect(url_for('pedidos'))
    return render_template("loginUser.html")

@app.route("/contato")
def contatos():
    return render_template("contato.html")

if __name__ == "__main__":
    app.run(debug=True)
