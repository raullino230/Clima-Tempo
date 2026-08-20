const inputCidade = document.getElementById("cidade");
const resultadoDiv = document.getElementById("resultado");

// Cada botao consulta um endpoint diferente usando a cidade preenchida.
document.getElementById("btn-clima").addEventListener("click", () => {
    buscarDados("/clima");
});

document.getElementById("btn-previsao").addEventListener("click", () => {
    buscarDados("/previsão");
});

async function buscarDados(endpoint) {
    /**
     * Consulta a API interna e delega a exibicao da resposta.
     *
     * @param {string} endpoint Rota Flask a ser consultada.
     * @returns {Promise<void>}
     */
    const cidade = inputCidade.value.trim();

    if (!cidade) {
        resultadoDiv.innerHTML = "<p>Digite uma cidade.</p>";
        return;
    }

    resultadoDiv.innerHTML = "<p>Carregando...</p>";

    try {
        const response = await fetch(`${endpoint}?cidade=${encodeURIComponent(cidade)}`);
        const dados = await response.json();

        if (!response.ok) {
            resultadoDiv.innerHTML = `<p>${dados.erro}</p>`;
            return;
        }

        mostrarResultado(endpoint, dados);
    } catch (erro) {
        resultadoDiv.innerHTML = "<p>Erro ao buscar os dados. Tente novamente.</p>";
    }
}

function mostrarResultado(endpoint, dados) {
    /**
     * Monta o conteudo HTML para o clima atual ou para a previsao diaria.
     *
     * @param {string} endpoint Rota que originou os dados.
     * @param {object} dados Resposta JSON devolvida pela WeatherAPI.
     */
    if (endpoint === "/clima") {
        resultadoDiv.innerHTML = `
            <h2>${dados.location.name}</h2>
            <p>🌡️ ${dados.current.temp_c}°C</p>
            <p>${dados.current.condition.text}</p>
        `;
    } else {
        let html = `<h2>Previsão para ${dados.location.name}</h2>`;
        dados.forecast.forecastday.forEach(dia => {
            html += `
                <div class="dia-card">
                    <h3>${dia.date}</h3>
                    <p>Máx: ${dia.day.maxtemp_c}°C | Mín: ${dia.day.mintemp_c}°C</p>
                    <p>${dia.day.condition.text}</p>
                </div>
            `;
        });
        resultadoDiv.innerHTML = html;
    }
}
