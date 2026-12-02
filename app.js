/**
 * Sapore Gourmet — Integrações da Tela de Resumo com a API Python
 * Estatísticas descritivas, gráfico Plotly e ranking de clientes.
 */

function escapeHtml(texto) {
    return String(texto ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

function obterUrlApi(rota) {
    const base = typeof SERVER_BASE_URL !== "undefined"
        ? SERVER_BASE_URL
        : (window.location.protocol.startsWith("http") ? "" : "http://localhost:8000");
    return `${base}${rota}`;
}

function formatarReal(valor) {
    if (valor === null || valor === undefined || valor === "") {
        return "—";
    }
    const numero = Number(valor);
    if (!Number.isFinite(numero)) {
        return "—";
    }
    return numero.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL",
    });
}

async function buscarJsonApi(rota) {
    const resposta = await fetch(obterUrlApi(rota), { cache: "no-store" });
    if (!resposta.ok) {
        throw new Error(`HTTP ${resposta.status}`);
    }
    return resposta.json();
}

function definirTextoElemento(id, texto) {
    const el = document.getElementById(id);
    if (el) {
        el.textContent = texto;
    }
}

function preencherEstatisticasFallback() {
    const ids = [
        "estatisticaTicketMedio",
        "estatisticaMediana",
        "estatisticaPercentil90",
        "estatisticaDesvioPadrao",
    ];
    ids.forEach((id) => definirTextoElemento(id, "—"));
}

async function carregarEstatisticasPedidos() {
    try {
        const dados = await buscarJsonApi("/api/vendas/resumo");
        if (!dados || typeof dados !== "object") {
            preencherEstatisticasFallback();
            return;
        }
        definirTextoElemento("estatisticaTicketMedio", formatarReal(dados.ticket_medio));
        definirTextoElemento("estatisticaMediana", formatarReal(dados.mediana));
        definirTextoElemento("estatisticaPercentil90", formatarReal(dados.percentil_90));
        definirTextoElemento("estatisticaDesvioPadrao", formatarReal(dados.desvio_padrao));
    } catch (erro) {
        console.warn("API de resumo de vendas indisponível:", erro);
        preencherEstatisticasFallback();
    }
}

function mostrarMensagemGraficoUnidade(mensagem) {
    const elemento = document.getElementById("graficoFaturamentoUnidade");
    const aviso = document.getElementById("graficoUnidadeErro");
    if (elemento) {
        if (typeof Plotly !== "undefined" && typeof Plotly.purge === "function") {
            Plotly.purge(elemento);
        }
        elemento.classList.add("hidden");
    }
    if (aviso) {
        aviso.textContent = mensagem;
        aviso.classList.remove("hidden");
    }
}

async function carregarGraficoFaturamentoUnidade() {
    const elemento = document.getElementById("graficoFaturamentoUnidade");
    const aviso = document.getElementById("graficoUnidadeErro");
    if (!elemento) {
        return;
    }

    try {
        const fig = await buscarJsonApi("/api/graficos/faturamento_por_unidade");
        if (typeof Plotly === "undefined") {
            mostrarMensagemGraficoUnidade("Biblioteca de gráficos não carregada no navegador.");
            return;
        }
        if (!fig || !Array.isArray(fig.data) || fig.data.length === 0) {
            mostrarMensagemGraficoUnidade("Ainda não há dados de vendas para exibir no gráfico.");
            return;
        }

        if (aviso) {
            aviso.classList.add("hidden");
        }
        elemento.classList.remove("hidden");

        await Plotly.react(
            elemento,
            fig.data,
            fig.layout || {},
            { responsive: true, displayModeBar: false }
        );
    } catch (erro) {
        console.warn("Erro ao carregar gráfico por unidade:", erro);
        mostrarMensagemGraficoUnidade(
            "Não foi possível carregar o gráfico porque o servidor local está desligado ou inacessível."
        );
    }
}

function criarBadgeNivel(nivel) {
    const textoNivel = String(nivel || "Regular");
    const ehVip = textoNivel.toUpperCase() === "VIP";
    const classes = ehVip
        ? "bg-amber-500/15 text-amber-300 border border-amber-400/30"
        : "bg-white/10 text-content-secondary border border-white/10";

    return `<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wide ${classes}">${escapeHtml(textoNivel)}</span>`;
}

function mostrarMensagemRanking(mensagem) {
    const tbody = document.getElementById("rankingClientesTableBody");
    const wrapper = document.getElementById("rankingClientesTabelaWrapper");
    const aviso = document.getElementById("rankingClientesErro");

    if (tbody) {
        tbody.innerHTML = "";
    }
    if (wrapper) {
        wrapper.classList.add("hidden");
    }
    if (aviso) {
        aviso.textContent = mensagem;
        aviso.classList.remove("hidden");
    }
}

async function carregarRankingClientes() {
    const tbody = document.getElementById("rankingClientesTableBody");
    const wrapper = document.getElementById("rankingClientesTabelaWrapper");
    const aviso = document.getElementById("rankingClientesErro");
    if (!tbody) {
        return;
    }

    try {
        const ranking = await buscarJsonApi("/api/vendas/ranking");
        if (!Array.isArray(ranking) || ranking.length === 0) {
            mostrarMensagemRanking("Nenhum cliente com pedidos encontrado para montar o ranking.");
            return;
        }

        if (aviso) {
            aviso.classList.add("hidden");
        }
        if (wrapper) {
            wrapper.classList.remove("hidden");
        }

        tbody.innerHTML = ranking.map((cliente, idx) => {
            const posicao = escapeHtml(cliente.posicao ?? (idx + 1));
            const nome = escapeHtml(cliente.nome || "—");
            const bairro = escapeHtml(cliente.bairro || "—");
            const pedidos = escapeHtml(cliente.pedidos ?? 0);
            const gasto = escapeHtml(formatarReal(cliente.gasto_total));
            const badgeNivel = criarBadgeNivel(cliente.nivel);

            return `
                <tr class="hover:bg-surface-rowHover transition-gourmet">
                    <td class="py-2.5 px-3 font-mono font-bold text-amber-400">#${posicao}</td>
                    <td class="py-2.5 px-3 font-semibold text-white">${nome}</td>
                    <td class="py-2.5 px-3 text-content-secondary">${bairro}</td>
                    <td class="py-2.5 px-3 font-mono text-white">${pedidos}</td>
                    <td class="py-2.5 px-3 font-mono font-semibold text-emerald-400">${gasto}</td>
                    <td class="py-2.5 px-3">${badgeNivel}</td>
                </tr>
            `;
        }).join("");
    } catch (erro) {
        console.warn("Erro ao carregar ranking de clientes:", erro);
        mostrarMensagemRanking(
            "Não foi possível carregar o ranking de clientes porque a API está fora do ar."
        );
    }
}

async function atualizarDadosResumoApi() {
    await Promise.allSettled([
        carregarEstatisticasPedidos(),
        carregarGraficoFaturamentoUnidade(),
        carregarRankingClientes(),
    ]);
}

document.addEventListener("DOMContentLoaded", function () {
    atualizarDadosResumoApi();
});
