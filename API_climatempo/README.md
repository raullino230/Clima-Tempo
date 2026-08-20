# ClimaTempo

Uma aplicacao web em Flask para consultar o clima atual e a previsao do tempo
para os proximos três dias. A interface esta em portugues e os dados sao
fornecidos pela [WeatherAPI](https://www.weatherapi.com/).

## Recursos

- Pesquisa do clima atual por cidade;
- Previsao diaria para sete dias;
- Interface responsiva para computador e celular;
- Respostas de API em JSON, que tambem podem ser consumidas por outros projetos.

## Tecnologias

- Python 3
- Flask
- Requests
- python-dotenv
- JavaScript, HTML e CSS

## Estrutura do projeto

```text
API_climatempo/
|-- main.py                    # Rotas Flask e inicializacao da aplicacao
|-- config.py                  # Leitura de variaveis de ambiente
|-- services/
|   `-- weather_service.py     # Comunicacao com a WeatherAPI
|-- templates/
|   `-- home.html              # Pagina principal
|-- static/
|   |-- script.js              # Pesquisa e exibicao dos dados
|   `-- home.css               # Estilos da interface
|-- requirements.txt           # Dependencias Python
`-- .env                       # Chave da API (nao versionar)
```

## Como executar localmente

1. Crie e ative um ambiente virtual:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Instale as dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

3. Crie uma conta na [WeatherAPI](https://www.weatherapi.com/signup.aspx) e
   obtenha uma chave de API.

4. Na raiz do projeto, crie o arquivo `.env` com o seguinte conteudo:

   ```env
   WEATHER_API_KEY=sua_chave_aqui
   ```

5. Inicie o servidor:

   ```powershell
   python main.py
   ```

6. Abra `http://127.0.0.1:5000` no navegador.

## Endpoints

| Metodo | Rota | Parametro | Descricao |
| --- | --- | --- | --- |
| GET | `/` | - | Exibe a interface web. |
| GET | `/clima` | `cidade` | Devolve o clima atual em JSON. |
| GET | `/previsão` | `cidade` | Devolve a previsao dos proximos sete dias em JSON. |

> Ao chamar manualmente a rota de previsao, codifique o acento na URL:
> `/previs%C3%A3o`. A interface do projeto ja faz isso automaticamente.

### Exemplos de consulta

```text
GET /clima?cidade=Sao%20Paulo
GET /previs%C3%A3o?cidade=Rio%20de%20Janeiro
```

Em uma consulta valida, a resposta inclui dados como nome da localizacao,
temperatura em graus Celsius, descricao da condicao e, na previsao, temperaturas
minima e maxima de cada dia.

## Fluxo da aplicacao

1. A pessoa informa uma cidade na pagina inicial.
2. O JavaScript chama `/clima` ou `/previsão`.
3. A rota Flask envia a cidade ao modulo `weather_service`.
4. O servico chama a WeatherAPI usando a chave guardada no `.env`.
5. O Flask devolve o JSON, e a pagina mostra o resultado.

## Seguranca e boas praticas

- Nunca publique o arquivo `.env` nem a chave da WeatherAPI.
- O `.gitignore` ja ignora `.env`, arquivos compilados do Python e ambientes
  virtuais.
- `debug=True` e apropriado apenas para desenvolvimento. Desative-o antes de
  publicar a aplicacao.

## Possiveis melhorias

- Diferenciar mensagens de cidade inexistente, chave invalida e indisponibilidade
  da API externa;
- Definir tempo limite para requisicoes HTTP;
- Adicionar testes automatizados para as rotas e servicos;
- Usar um servidor WSGI configurado para producao.
