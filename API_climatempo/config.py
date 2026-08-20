"""Configuracao central da API externa usada pela aplicacao.

As credenciais sao mantidas no arquivo ``.env`` para que nao sejam expostas no
codigo-fonte ou no controle de versao.
"""

import os

from dotenv import load_dotenv

# Carrega as variaveis definidas no arquivo .env antes de consulta-las.
load_dotenv()

# Chave fornecida pela WeatherAPI. Veja o README para instrucoes de configuracao.
API_KEY = os.getenv("WEATHER_API_KEY")
# Endereco base da API; os servicos acrescentam o recurso necessario a ele.
BASE_URL = "http://api.weatherapi.com/v1"
