"""Ponto de entrada da aplicacao web de clima e previsao do tempo."""

from flask import Flask, render_template, request

from services.weather_service import clima_cidade_atual, privisão_cidade_clima

app = Flask(__name__)


@app.route("/")
def home():
    """Renderiza a pagina inicial que permite pesquisar uma cidade."""
    return render_template("home.html")


@app.route("/clima")
def clima_cidade():
    """Retorna em JSON o clima atual da cidade recebida por query string.

    Query params:
        cidade: Cidade a ser consultada, por exemplo ``Sao Paulo``.
    """
    cidade = request.args.get("cidade")
    dados = clima_cidade_atual(cidade)
    if dados is None:
        return {"erro": "Cidade não encontrada"}, 404
    return dados


@app.route("/previsão")
def previsão_cidade():
    """Retorna em JSON a previsao de sete dias para uma cidade.

    Query params:
        cidade: Cidade a ser consultada, por exemplo ``Rio de Janeiro``.
    """
    cidade = request.args.get("cidade")
    dados = privisão_cidade_clima(cidade)
    if dados is None:
        return {"erro": "Cidade não encontrada"}, 404
    return dados


# Executa o servidor de desenvolvimento apenas quando este arquivo e chamado
# diretamente. Em producao, use um servidor WSGI, como o Gunicorn.
if __name__ == "__main__":
    app.run(debug=True)
