# -*- coding: utf-8 -*-
"""
Geração de gráficos Plotly serializados em dicionário para a API — Sapore Gourmet.
"""

import json
import plotly.graph_objects as go
from analise import vendas_por_unidade


def _para_lista(valor):
    """Converte sequências (incluindo Series/Arrays do Pandas/NumPy) em list Python."""
    if hasattr(valor, "tolist"):
        return valor.tolist()
    return list(valor)


def faturamento_por_unidade():
    """Gera o gráfico de barras de faturamento por unidade usando Plotly."""
    dados = vendas_por_unidade()

    if isinstance(dados, dict):
        unidades = _para_lista(dados.keys())
        faturamentos = _para_lista(dados.values())
    elif hasattr(dados, "columns"):
        unidades = _para_lista(dados["unidade"])
        faturamentos = _para_lista(dados["faturamento"])
    else:
        unidades = _para_lista([item.get("unidade", "") for item in dados])
        faturamentos = _para_lista([float(item.get("faturamento") or 0) for item in dados])

    fig = go.Figure(
        data=[
            go.Bar(
                x=unidades,
                y=faturamentos,
                marker_color="#0030D6",
                hovertemplate="<b>%{x}</b><br>Faturamento: R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E5E7EB", family="Plus Jakarta Sans, sans-serif", size=12),
        margin=dict(l=48, r=16, t=16, b=40),
        xaxis=dict(
            title="Unidade",
            showgrid=False,
            zeroline=False,
            linecolor="rgba(255,255,255,0.1)",
        ),
        yaxis=dict(
            title="Faturamento (R$)",
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False,
            tickprefix="R$ ",
        ),
        separators=",.",
    )

    return json.loads(fig.to_json())


GRAFICOS_DISPONIVEIS = {
    "faturamento_por_unidade": faturamento_por_unidade,
}
