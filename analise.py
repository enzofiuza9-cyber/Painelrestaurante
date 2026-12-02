# -*- coding: utf-8 -*-
"""
Módulo de análise estatística de vendas e clientes — Sapore Gourmet.
Calcula indicadores sobre pedidos.json e clientes.json usando a biblioteca padrão.
"""

import json
import math
import os
import statistics

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_PEDIDOS = os.path.join(BASE_DIR, "pedidos.json")
ARQUIVO_CLIENTES = os.path.join(BASE_DIR, "clientes.json")
VALOR_MINIMO_VIP = 800.0


def _carregar_json(caminho):
    """Lê um arquivo JSON de lista com fallback seguro para lista vazia."""
    if not os.path.exists(caminho):
        return []
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
            return dados if isinstance(dados, list) else []
    except Exception:
        return []


def _apenas_digitos(valor):
    """Extrai apenas os dígitos numéricos de uma string."""
    return "".join(filter(str.isdigit, str(valor or "")))


def _calcular_percentil(valores_ordenados, percentil):
    """Calcula percentil (0..100) com interpolação linear sobre lista ordenada."""
    n = len(valores_ordenados)
    if n == 0:
        return 0.0
    if n == 1:
        return float(valores_ordenados[0])
    pos = (percentil / 100.0) * (n - 1)
    base = math.floor(pos)
    topo = math.ceil(pos)
    if base == topo:
        return float(valores_ordenados[base])
    fracao = pos - base
    return float(
        valores_ordenados[base]
        + (valores_ordenados[topo] - valores_ordenados[base]) * fracao
    )


def resumo_vendas():
    """Retorna estatísticas descritivas dos valores totais de pedidos."""
    pedidos = _carregar_json(ARQUIVO_PEDIDOS)
    totais = []
    for pedido in pedidos:
        if not isinstance(pedido, dict):
            continue
        valor = pedido.get("total")
        if valor is None:
            continue
        try:
            totais.append(float(valor))
        except (TypeError, ValueError):
            continue

    if not totais:
        return {
            "total_pedidos": 0,
            "faturamento_total": 0.0,
            "ticket_medio": 0.0,
            "mediana": 0.0,
            "percentil_90": 0.0,
            "desvio_padrao": 0.0,
        }

    totais_ordenados = sorted(totais)
    return {
        "total_pedidos": len(totais),
        "faturamento_total": round(sum(totais), 2),
        "ticket_medio": round(statistics.mean(totais), 2),
        "mediana": round(statistics.median(totais_ordenados), 2),
        "percentil_90": round(_calcular_percentil(totais_ordenados, 90), 2),
        "desvio_padrao": round(statistics.stdev(totais), 2) if len(totais) >= 2 else 0.0,
    }


def vendas_por_unidade():
    """Agrupa pedidos e faturamento por unidade, ordenados do maior faturamento para o menor."""
    pedidos = _carregar_json(ARQUIVO_PEDIDOS)
    acumulado = {}

    for pedido in pedidos:
        if not isinstance(pedido, dict):
            continue
        unidade = str(pedido.get("unidade") or "Não informada").strip() or "Não informada"
        try:
            total = float(pedido.get("total") or 0)
        except (TypeError, ValueError):
            total = 0.0

        if unidade not in acumulado:
            acumulado[unidade] = {"unidade": unidade, "pedidos": 0, "faturamento": 0.0}
        acumulado[unidade]["pedidos"] += 1
        acumulado[unidade]["faturamento"] += total

    resultado = [
        {
            "unidade": item["unidade"],
            "pedidos": item["pedidos"],
            "faturamento": round(item["faturamento"], 2),
        }
        for item in acumulado.values()
    ]
    resultado.sort(key=lambda item: item["faturamento"], reverse=True)
    return resultado


def ranking_clientes(limite=10):
    """Retorna os clientes com maior gasto total, cruzando pedidos.json e clientes.json."""
    pedidos = _carregar_json(ARQUIVO_PEDIDOS)
    clientes = _carregar_json(ARQUIVO_CLIENTES)

    mapa_clientes = {}
    for cliente in clientes:
        if not isinstance(cliente, dict):
            continue
        cpf = _apenas_digitos(cliente.get("cpf"))
        if cpf:
            mapa_clientes[cpf] = cliente

    gastos_por_cpf = {}
    for pedido in pedidos:
        if not isinstance(pedido, dict):
            continue
        cpf = _apenas_digitos(pedido.get("cpf_cliente"))
        if not cpf:
            continue
        try:
            total = float(pedido.get("total") or 0)
        except (TypeError, ValueError):
            total = 0.0

        if cpf not in gastos_por_cpf:
            gastos_por_cpf[cpf] = {"pedidos": 0, "gasto_total": 0.0}
        gastos_por_cpf[cpf]["pedidos"] += 1
        gastos_por_cpf[cpf]["gasto_total"] += total

    ordenados = sorted(
        gastos_por_cpf.items(),
        key=lambda par: (par[1]["gasto_total"], par[1]["pedidos"]),
        reverse=True,
    )

    ranking = []
    for pos, (cpf, dados) in enumerate(ordenados[:limite], start=1):
        cliente_info = mapa_clientes.get(cpf, {})
        gasto_total = round(dados["gasto_total"], 2)
        nome = str(cliente_info.get("nome") or f"Cliente #{cpf[-4:]}").strip()
        bairro = str(cliente_info.get("bairro") or "—").strip() or "—"
        nivel = "VIP" if gasto_total >= VALOR_MINIMO_VIP else "Regular"

        ranking.append(
            {
                "posicao": pos,
                "cpf": cpf,
                "nome": nome,
                "bairro": bairro,
                "pedidos": dados["pedidos"],
                "gasto_total": gasto_total,
                "nivel": nivel,
            }
        )
    return ranking
