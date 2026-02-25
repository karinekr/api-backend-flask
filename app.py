from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

usuarios = []from flask import Flask, request, jsonify

app = Flask(__name__)

usuarios = []

@app.route("/")
def home():
    return jsonify({"mensagem": "API da Ka rodando 🚀"})

@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify(usuarios)

@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    dados = request.get_json()
    
    novo_usuario = {
        "id": len(usuarios) + 1,
        "nome": dados["nome"],
        "email": dados["email"]
    }

    usuarios.append(novo_usuario)
    return jsonify(novo_usuario), 201


if __name__ == "__main__":
    app.run(debug=True)
