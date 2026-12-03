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
        try:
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
        except Exception as erro:
            print(erro)
            return render_template('criarUser.html', erro="Não foi possivel cadastrar usuarios, tente novamente mais tarde")
    return render_template("criarUser.html")

@app.route("/pedidos")
def pedidos():
    conexao = None
    try:
        conexao = conectar_banco()
        with conexao.cursor() as cursor:
            cursor.execute(
                "select p.ped_nome,p.ped_descricao,u.usu_nome,u.usu_email from pedidos p inner join usuarios u on p.ped_id_user = u.usu_id"
            )
            pedidos = cursor.fetchall()
    except Exception as erro:
        print(erro)
        return render_template("pedidos.html", erro="Não foi possível carregar os pedidos. Tente novamente mais tarde."), 500
    finally:
        if conexao is not None:
            conexao.close()
    return render_template("pedidos.html",pedidos=pedidos)

@app.route("/pedido/criar", methods=["GET","POST"])
def criarPedido():
    # ver se o usuário está conectado
    if "usu_id" not in session:
        return render_template("loginUser.html", erro = "O usuário não está logado!")
    if request.method == 'POST':
        nome = request.form.get("nome", '').strip() 
        descricao = request.form.get("descricao", '').strip()
        usu_id = session["usu_id"] # recupera o ID armazenado durante o login
        if not nome or not descricao: # verifica se tem algum campo vazio
            return render_template ("criarPedido.html", erro = "Preencha todos os campos")
        conexao = conectar_banco()
        try:
            with conexao.cursor() as cursor: # cursor.execute -> executa o comando SQL
                cursor.execute( "INSERT INTO pedidos (ped_nome,ped_descricao,ped_id_user) VALUES (%s, %s, %s)", (nome, descricao, usu_id)) # %s é um marcador de posição
            conexao.commit() # confirma a alteração no banco de dados
        except Exception as erro:
            print(erro)
            conexao.rollback()
            return render_template("criarPedido.html", erro = "Erro ao cadastrar o pedido!")
        finally:
            conexao.close()
        return redirect(url_for("pedidos"))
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
                return render_template('loginUser.html',erro="Email ou Senha Incorretos")
        session["usu_id"] = dadosUser['usu_id']
        return redirect(url_for('pedidos'))
    return render_template("loginUser.html")

@app.route("/contato")
def contatos():
    return render_template("contato.html")

@app.route('/logout', methods=["POST"])
def logoutUser():
    session.clear()
    return redirect(url_for('loginUser'))

if __name__ == "__main__":
    app.run(debug=True)
