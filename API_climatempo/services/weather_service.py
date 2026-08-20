"""Funcoes de comunicacao com a WeatherAPI.

Este modulo concentra as requisicoes HTTP para que as rotas Flask apenas
recebam a entrada do usuario e devolvam a resposta adequada.
"""

import requests

from config import API_KEY, BASE_URL


def clima_cidade_atual(cidade):
    """Busca as condicoes meteorologicas atuais para uma cidade.

    Args:
        cidade: Nome da cidade ou localizacao aceita pela WeatherAPI.

    Returns:
        dict: Resposta JSON da WeatherAPI em caso de sucesso.
        None: Quando a API nao responde com o status HTTP 200.
    """
    url = f"{BASE_URL}/current.json"
    params = {"key": API_KEY, "q": cidade, "lang": "pt"}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    return response.json()


def privisão_cidade_clima(cidade):
    """Busca a previsao meteorologica para os proximos sete dias.

    Args:
        cidade: Nome da cidade ou localizacao aceita pela WeatherAPI.

    Returns:
        dict: Resposta JSON com localizacao e previsoes diarias.
        None: Quando a API nao responde com o status HTTP 200.
    """
    url = f"{BASE_URL}/forecast.json"
    params = {"key": API_KEY, "q": cidade, "days": 7, "lang": "pt"}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    return response.json()
