# -*- coding: utf-8 -*-
import json
import os

with open('clientes.json', 'r', encoding='utf-8') as f:
    clientes_data = json.load(f)

with open('pedidos.json', 'r', encoding='utf-8') as f:
    pedidos_data = json.load(f)

clientes_json_str = json.dumps(clientes_data, ensure_ascii=False)
pedidos_json_str = json.dumps(pedidos_data, ensure_ascii=False)

html_template = '''<!DOCTYPE html>
<html lang="pt-BR" class="h-full">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>Sapore Gourmet — Sistema Integrado de Gestão</title>

    <!-- Google Fonts: Plus Jakarta Sans & JetBrains Mono -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>

    <!-- Configuração de Design Tokens do DESIGN.md -->
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        canvas: {
                            outer: '#2D1719',
                        },
                        surface: {
                            base: '#151314',
                            sidebar: '#232323',
                            card: '#313131',
                            panel: '#3A3A3D',
                            summary: '#4E4E4E',
                            input: '#1C1C1C',
                            rowHover: '#262626',
                            ticket: '#2C2B2E',
                        },
                        brand: {
                            primary: '#EC5B56',
                            hover: '#D94540',
                            glow: 'rgba(236, 91, 86, 0.4)',
                        },
                        semantic: {
                            completed: '#207F23',
                            pending: '#E67E22',
                            cancelled: '#C0392B',
                            star: '#F1C40F',
                        },
                        content: {
                            primary: '#FFFFFF',
                            secondary: '#A0A0A0',
                            muted: '#6E6E6E',
                            accent: '#EC5B56',
                        }
                    },
                    borderRadius: {
                        'card': '16px',
                        'panel': '24px',
                        'frame': '32px',
                    },
                    fontFamily: {
                        sans: ['"Plus Jakarta Sans"', 'Inter', 'sans-serif'],
                        mono: ['"JetBrains Mono"', 'monospace'],
                    },
                    boxShadow: {
                        'card-elevated': '0 10px 24px rgba(0, 0, 0, 0.35)',
                        'btn-glow': '0 4px 14px rgba(236, 91, 86, 0.4)',
                        'canvas-ambient': '0 30px 80px rgba(0, 0, 0, 0.7), 0 0 40px rgba(236, 91, 86, 0.08)',
                    }
                }
            }
        }
    </script>

    <style>
        :root {
            --bg-canvas-outer: #2D1719;
            --bg-surface-base: #151314;
            --bg-surface-sidebar: #232323;
            --bg-surface-card: #313131;
            --color-accent-primary: #EC5B56;
            --color-accent-hover: #D94540;
            --color-status-completed: #207F23;
            --color-status-pending: #E67E22;
            --color-status-cancelled: #C0392B;
        }

        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background: radial-gradient(circle at 50% 10%, #35171B 0%, #1D0F11 40%, #120809 100%);
            color: #FFFFFF;
            min-height: 100vh;
        }

        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #1C1C1C;
        }
        ::-webkit-scrollbar-thumb {
            background: #383838;
            border-radius: 9999px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #EC5B56;
        }

        .transition-gourmet {
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        }

        /* Efeito de Ticket Cutout (Cupom Gastronômico do DESIGN.md Seção 5.7) */
        .ticket-wrapper {
            position: relative;
            background: linear-gradient(180deg, #38373B 0%, #28272A 100%);
            border-radius: 20px;
            overflow: visible;
        }

        .ticket-perforation-divider {
            position: relative;
            display: flex;
            align-items: center;
            width: 100%;
            height: 24px;
            margin: 12px 0;
        }

        .ticket-cutout-left {
            position: absolute;
            left: -12px;
            width: 24px;
            height: 24px;
            background-color: #151314;
            border-radius: 9999px;
            box-shadow: inset -2px 0 3px rgba(0, 0, 0, 0.5);
            z-index: 10;
        }

        .ticket-cutout-right {
            position: absolute;
            right: -12px;
            width: 24px;
            height: 24px;
            background-color: #151314;
            border-radius: 9999px;
            box-shadow: inset 2px 0 3px rgba(0, 0, 0, 0.5);
            z-index: 10;
        }

        .ticket-line {
            width: 100%;
            border-bottom: 2px dashed rgba(255, 255, 255, 0.18);
        }
    </style>
</head>

<body class="h-full flex flex-col p-2 sm:p-4 lg:p-6 overflow-x-hidden">

    <!-- CONTAINER MESTRE DA APLICAÇÃO (Responsivo Desktop & Mobile de Alta Densidade) -->
    <div class="w-full max-w-7xl mx-auto flex-1 bg-surface-base rounded-2xl md:rounded-frame border border-white/10 shadow-canvas-ambient flex flex-col lg:flex-row overflow-hidden relative min-h-[640px]">

        <!-- ========================================================================================= -->
        <!-- SIDEBAR DE NAVEGAÇÃO (DESKTOP) / HEADER SUPERIOR (MOBILE) -->
        <!-- ========================================================================================= -->
        <aside class="w-full lg:w-64 bg-surface-sidebar flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-white/5 p-3 sm:p-5 shrink-0 z-20">
            
            <!-- Topo: Marca & Status -->
            <div>
                <div class="flex items-center justify-between lg:justify-start gap-3 mb-3 lg:mb-8">
                    <div class="flex items-center gap-3">
                        <!-- Logo com gradiente quente fogo (#FF4B2B -> #FF416C -> #FFA000) -->
                        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-[#FF4B2B] via-[#FF416C] to-[#FFA000] flex items-center justify-center shadow-md shadow-red-500/20 shrink-0">
                            <svg class="w-5 h-5 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>
                            </svg>
                        </div>
                        <div>
                            <h1 class="text-sm sm:text-base font-bold text-white tracking-tight flex items-center gap-1.5">
                                SAPORE <span class="text-[9px] uppercase tracking-widest px-1.5 py-0.5 rounded-full bg-brand-primary/20 text-brand-primary border border-brand-primary/30">ChefOS</span>
                            </h1>
                            <p class="text-[11px] text-content-secondary hidden sm:block">Gestão & Delivery</p>
                        </div>
                    </div>

                    <!-- Indicador de Status Mobile -->
                    <div class="flex lg:hidden items-center gap-1.5 px-2.5 py-1 rounded-full bg-emerald-500/10 text-emerald-400 text-[10px] font-semibold border border-emerald-500/20">
                        <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
                        160 Pedidos
                    </div>
                </div>

                <!-- NAVEGAÇÃO PRINCIPAL (APENAS AS 2 TELAS SOLICITADAS) -->
                <nav class="flex lg:flex-col gap-1.5">
                    <p class="hidden lg:block text-[10px] font-bold text-content-muted uppercase tracking-wider px-3 mb-1">Módulos do Sistema</p>
                    
                    <!-- Tela 1: Resumo do Restaurante -->
                    <button 
                        id="navBtnResumo" 
                        onclick="navegarPara('resumo')"
                        class="nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-semibold text-xs sm:text-sm transition-gourmet bg-brand-primary text-white shadow-btn-glow">
                        <div class="flex items-center gap-2.5">
                            <svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/></svg>
                            <span class="truncate">Resumo Geral</span>
                        </div>
                        <span class="nav-indicator hidden lg:inline-block w-2 h-2 rounded-full bg-white shadow-sm"></span>
                    </button>

                    <!-- Tela 2: Gestão de Clientes -->
                    <button 
                        id="navBtnClientes" 
                        onclick="navegarPara('clientes')"
                        class="nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-medium text-xs sm:text-sm text-content-secondary hover:text-white hover:bg-white/5 transition-gourmet">
                        <div class="flex items-center gap-2.5">
                            <svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
                            <span class="truncate">Gestão de Clientes</span>
                        </div>
                        <span class="nav-indicator hidden w-2 h-2 rounded-full bg-white shadow-sm"></span>
                    </button>
                </nav>
            </div>

            <!-- Rodapé da Sidebar (Desktop) -->
            <div class="hidden lg:block pt-5 border-t border-white/5 space-y-3">
                <div class="flex items-center justify-between p-2 rounded-xl bg-white/5">
                    <div class="flex items-center gap-2.5">
                        <div class="w-8 h-8 rounded-full bg-gradient-to-br from-amber-500 to-rose-600 flex items-center justify-center font-bold text-[11px] text-white">
                            CH
                        </div>
                        <div class="truncate">
                            <p class="text-xs font-semibold text-white truncate">Chef Administrador</p>
                            <p class="text-[10px] text-brand-primary">Cozinha Ativa</p>
                        </div>
                    </div>
                    <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
                </div>
                <!-- Card de Status do Arquivo / Sincronização -->
                <div onclick="abrirModalSincronizacao()" class="cursor-pointer p-2.5 rounded-xl bg-white/5 hover:bg-white/10 transition-gourmet flex items-center justify-between border border-white/5">
                    <div class="flex items-center gap-2 overflow-hidden">
                        <span id="sidebarSyncDot" class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse shrink-0"></span>
                        <div class="truncate">
                            <p class="text-[11px] font-bold text-white truncate">clientes.json</p>
                            <p id="sidebarSyncSubtitle" class="text-[9px] text-emerald-400 truncate">Sincronizado no disco</p>
                        </div>
                    </div>
                    <svg class="w-3.5 h-3.5 text-content-secondary shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m9 18 6-6-6-6"/></svg>
                </div>

                <div class="flex items-center justify-between text-[10px] text-content-muted px-1 font-mono">
                    <span id="footerDbStatus">70 Clientes • 160 Pedidos</span>
                    <span>v2.2</span>
                </div>
            </div>

        </aside>


        <!-- ========================================================================================= -->
        <!-- ÁREA CENTRAL DE CONTEÚDO (APENAS AS 2 TELAS) -->
        <!-- ========================================================================================= -->
        <main class="flex-1 flex flex-col overflow-y-auto bg-surface-base">

            <!-- ===================================================================================== -->
            <!-- TELA 1: RESUMO DO RESTAURANTE (DASHBOARD COM DADOS REAIS DE pedidos.json e clientes.json) -->
            <!-- ===================================================================================== -->
            <section id="telaResumo" class="p-3 sm:p-6 lg:p-7 flex flex-col gap-5 sm:gap-6">
                
                <!-- Cabeçalho do Resumo -->
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                    <div>
                        <h2 class="text-lg sm:text-2xl font-bold text-white tracking-tight flex items-center gap-2">
                            <span>Resumo Operacional do Restaurante</span>
                            <span class="text-xs font-semibold text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">Base Oficial</span>
                        </h2>
                        <p class="text-xs sm:text-sm text-content-secondary mt-0.5">
                            Indicadores calculados dinamicamente com base em <strong class="text-white font-mono">pedidos.json</strong> e <strong class="text-white font-mono">clientes.json</strong>.
                        </p>
                    </div>

                    <!-- Botões de Ação Rápida -->
                    <div class="flex items-center gap-2">
                        <button 
                            onclick="abrirModalCliente()" 
                            class="h-9 sm:h-10 px-4 rounded-full bg-brand-primary hover:bg-brand-hover text-white text-xs font-bold flex items-center gap-2 shadow-btn-glow transition-gourmet">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
                            <span>Cadastrar Cliente</span>
                        </button>
                        <button 
                            onclick="navegarPara('clientes')" 
                            class="h-9 sm:h-10 px-3.5 rounded-full bg-surface-card hover:bg-white/10 text-white text-xs font-semibold border border-white/10 flex items-center gap-1.5 transition-gourmet">
                            <span>Ver Clientes</span>
                            <svg class="w-3.5 h-3.5 text-content-secondary" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m9 18 6-6-6-6"/></svg>
                        </button>
                    </div>
                </div>

                <!-- 1. Grid de Métricas Principais (KPIs em Cards do DESIGN.md) -->
                <div class="grid grid-cols-2 lg:grid-cols-4 gap-2.5 sm:gap-4">
                    
                    <!-- KPI 1: Número de Pedidos -->
                    <div class="bg-surface-card p-3.5 sm:p-4 rounded-card border border-white/5 hover:border-white/10 transition-gourmet flex flex-col justify-between">
                        <div class="flex items-center justify-between text-content-secondary mb-1">
                            <span class="text-[11px] sm:text-xs font-semibold uppercase tracking-wider">Número de Pedidos</span>
                            <div class="w-7 h-7 rounded-full bg-white/5 flex items-center justify-center text-amber-400">
                                <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/></svg>
                            </div>
                        </div>
                        <div>
                            <div class="flex items-baseline gap-2">
                                <span id="kpiTotalPedidos" class="text-xl sm:text-3xl font-extrabold text-white">160</span>
                                <span class="text-[10px] sm:text-[11px] font-semibold text-emerald-400">pedidos.json</span>
                            </div>
                            <p id="kpiSubPedidos" class="text-[10px] text-content-muted mt-0.5">57 delivery • 59 mesa • 44 balcão</p>
                        </div>
                    </div>

                    <!-- KPI 2: Total de Clientes Cadastrados -->
                    <div class="bg-surface-card p-3.5 sm:p-4 rounded-card border border-white/5 hover:border-white/10 transition-gourmet flex flex-col justify-between">
                        <div class="flex items-center justify-between text-content-secondary mb-1">
                            <span class="text-[11px] sm:text-xs font-semibold uppercase tracking-wider">Total de Clientes</span>
                            <div class="w-7 h-7 rounded-full bg-brand-primary/10 flex items-center justify-center text-brand-primary">
                                <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
                            </div>
                        </div>
                        <div>
                            <div class="flex items-baseline gap-2">
                                <span id="kpiTotalClientes" class="text-xl sm:text-3xl font-extrabold text-white">70</span>
                                <span class="text-[10px] sm:text-[11px] font-semibold text-brand-primary">clientes.json</span>
                            </div>
                            <p id="kpiSubClientes" class="text-[10px] text-content-muted mt-0.5">52 aceitam promoções (74%)</p>
                        </div>
                    </div>

                    <!-- KPI 3: Ticket Médio -->
                    <div class="bg-surface-card p-3.5 sm:p-4 rounded-card border border-white/5 hover:border-white/10 transition-gourmet flex flex-col justify-between">
                        <div class="flex items-center justify-between text-content-secondary mb-1">
                            <span class="text-[11px] sm:text-xs font-semibold uppercase tracking-wider">Ticket Médio</span>
                            <div class="w-7 h-7 rounded-full bg-emerald-500/10 flex items-center justify-center text-emerald-400">
                                <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
                            </div>
                        </div>
                        <div>
                            <div class="flex items-baseline gap-1">
                                <span class="text-xs sm:text-sm font-semibold text-content-secondary">R$</span>
                                <span id="kpiTicketMedio" class="text-xl sm:text-3xl font-extrabold text-white">84,10</span>
                            </div>
                            <p class="text-[10px] text-emerald-400 mt-0.5">Média por pedido realizado</p>
                        </div>
                    </div>

                    <!-- KPI 4: Faturamento Total -->
                    <div class="bg-surface-card p-3.5 sm:p-4 rounded-card border border-white/5 hover:border-white/10 transition-gourmet flex flex-col justify-between">
                        <div class="flex items-center justify-between text-content-secondary mb-1">
                            <span class="text-[11px] sm:text-xs font-semibold uppercase tracking-wider">Faturamento Total</span>
                            <div class="w-7 h-7 rounded-full bg-white/5 flex items-center justify-center text-rose-400">
                                <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
                            </div>
                        </div>
                        <div>
                            <div class="flex items-baseline gap-1">
                                <span class="text-xs sm:text-sm font-semibold text-content-secondary">R$</span>
                                <span id="kpiFaturamentoTotal" class="text-xl sm:text-3xl font-extrabold text-white">13.455,70</span>
                            </div>
                            <p class="text-[10px] text-content-muted mt-0.5">Soma de todos os 160 pedidos</p>
                        </div>
                    </div>

                </div>

                <!-- 2. Detalhamento Operacional: Modalidades, Unidades e Pratos Populares -->
                <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
                    
                    <!-- Bloco A: Modalidades & Unidades de Pedido -->
                    <div class="bg-surface-card p-4 sm:p-5 rounded-card border border-white/5 space-y-4">
                        <div class="flex items-center justify-between">
                            <h3 class="text-sm font-bold text-white flex items-center gap-1.5">
                                <span>Distribuição por Tipo</span>
                            </h3>
                            <span class="text-[10px] text-brand-primary font-mono font-semibold">160 Pedidos</span>
                        </div>
                        
                        <!-- Barras de Tipos -->
                        <div class="space-y-2.5">
                            <div>
                                <div class="flex justify-between text-xs mb-1">
                                    <span class="text-content-secondary flex items-center gap-1.5">
                                        <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
                                        Consumo na Mesa
                                    </span>
                                    <span id="statMesa" class="font-bold text-white font-mono">59 (36.9%)</span>
                                </div>
                                <div class="w-full h-1.5 rounded-full bg-surface-input overflow-hidden">
                                    <div class="h-full bg-emerald-400 rounded-full" style="width: 36.9%"></div>
                                </div>
                            </div>

                            <div>
                                <div class="flex justify-between text-xs mb-1">
                                    <span class="text-content-secondary flex items-center gap-1.5">
                                        <span class="w-2 h-2 rounded-full bg-brand-primary"></span>
                                        Delivery / Entrega
                                    </span>
                                    <span id="statDelivery" class="font-bold text-white font-mono">57 (35.6%)</span>
                                </div>
                                <div class="w-full h-1.5 rounded-full bg-surface-input overflow-hidden">
                                    <div class="h-full bg-brand-primary rounded-full" style="width: 35.6%"></div>
                                </div>
                            </div>

                            <div>
                                <div class="flex justify-between text-xs mb-1">
                                    <span class="text-content-secondary flex items-center gap-1.5">
                                        <span class="w-2 h-2 rounded-full bg-amber-400"></span>
                                        Retirada no Balcão
                                    </span>
                                    <span id="statBalcao" class="font-bold text-white font-mono">44 (27.5%)</span>
                                </div>
                                <div class="w-full h-1.5 rounded-full bg-surface-input overflow-hidden">
                                    <div class="h-full bg-amber-400 rounded-full" style="width: 27.5%"></div>
                                </div>
                            </div>
                        </div>

                        <!-- Unidades do Restaurante -->
                        <div class="pt-3 border-t border-white/5">
                            <span class="text-[10px] font-bold text-content-muted uppercase tracking-wider block mb-2">Desempenho por Unidade</span>
                            <div class="grid grid-cols-2 gap-2 text-xs">
                                <div class="bg-surface-input p-2 rounded-xl">
                                    <span class="text-[10px] text-content-muted block">Barra da Tijuca</span>
                                    <span class="font-bold text-white font-mono">55 pedidos</span>
                                </div>
                                <div class="bg-surface-input p-2 rounded-xl">
                                    <span class="text-[10px] text-content-muted block">Tijuca</span>
                                    <span class="font-bold text-white font-mono">41 pedidos</span>
                                </div>
                                <div class="bg-surface-input p-2 rounded-xl">
                                    <span class="text-[10px] text-content-muted block">Copacabana</span>
                                    <span class="font-bold text-white font-mono">36 pedidos</span>
                                </div>
                                <div class="bg-surface-input p-2 rounded-xl">
                                    <span class="text-[10px] text-content-muted block">Centro</span>
                                    <span class="font-bold text-white font-mono">28 pedidos</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Bloco B: Pratos Mais Vendidos (Popular Dishes - DESIGN.md Seção 5.3) -->
                    <div class="bg-surface-card p-4 sm:p-5 rounded-card border border-white/5">
                        <div class="flex items-center justify-between mb-3">
                            <h3 class="text-sm font-bold text-white flex items-center gap-1.5">
                                <span>🔥 Pratos Mais Populares</span>
                            </h3>
                            <span class="text-[10px] text-amber-400 font-bold">Top Vendas</span>
                        </div>
                        <div id="resumoTopPratos" class="space-y-2.5 text-xs">
                            <!-- Preenchido dinamicamente via JS -->
                        </div>
                    </div>

                    <!-- Bloco C: Bairros com Mais Clientes & Programa de Fidelidade -->
                    <div class="bg-gradient-to-br from-[#2D1719] to-[#1F1113] p-4 sm:p-5 rounded-card border border-brand-primary/20 flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between mb-2">
                                <span class="text-[10px] font-bold text-brand-primary uppercase tracking-widest">Demografia de Clientes</span>
                                <span id="resumoTotalBairrosBadge" class="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded-full">-- Bairros</span>
                            </div>
                            <h3 class="text-base font-bold text-white mb-2">Concentração por Bairro</h3>
                            
                            <div id="resumoTopBairros" class="space-y-2 text-xs mb-3">
                                <!-- Preenchido dinamicamente -->
                            </div>

                            <div class="p-2.5 rounded-xl bg-black/40 border border-white/5 text-xs space-y-1">
                                <div class="flex justify-between">
                                    <span class="text-content-secondary">Aceitam Promoções WhatsApp:</span>
                                    <span id="resumoPromoText" class="font-bold text-emerald-400">52 de 70 (74%)</span>
                                </div>
                                <div class="flex justify-between">
                                    <span class="text-content-secondary">Clientes com Compras:</span>
                                    <span id="resumoClientesCompraram" class="font-bold text-white">20 clientes ativos</span>
                                </div>
                            </div>
                        </div>

                        <button 
                            onclick="navegarPara('clientes')" 
                            class="mt-4 w-full h-10 rounded-full bg-brand-primary hover:bg-brand-hover text-white text-xs font-bold flex items-center justify-center gap-2 shadow-btn-glow transition-gourmet">
                            <span>Gerenciar Todos os 70 Clientes</span>
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
                        </button>
                    </div>

                </div>

                <!-- 3. Lista dos Últimos Pedidos Realizados -->
                <div class="bg-surface-card p-4 sm:p-5 rounded-card border border-white/5">
                    <div class="flex items-center justify-between mb-3">
                        <div>
                            <h3 class="text-sm font-bold text-white">Últimos Pedidos do Restaurante</h3>
                            <p class="text-[11px] text-content-secondary">Pedidos recentes integrados com a base de clientes</p>
                        </div>
                        <span class="text-[10px] font-mono text-content-muted">Atualizado em tempo real</span>
                    </div>

                    <div class="overflow-x-auto">
                        <table class="w-full text-left border-collapse text-xs">
                            <thead>
                                <tr class="bg-surface-input text-content-muted uppercase tracking-wider text-[10px] font-mono">
                                    <th class="py-2.5 px-3"># ID</th>
                                    <th class="py-2.5 px-3">Cliente (CPF)</th>
                                    <th class="py-2.5 px-3">Unidade</th>
                                    <th class="py-2.5 px-3">Tipo</th>
                                    <th class="py-2.5 px-3">Itens</th>
                                    <th class="py-2.5 px-3">Total</th>
                                    <th class="py-2.5 px-3">Horário</th>
                                </tr>
                            </thead>
                            <tbody id="ultimosPedidosTableBody" class="divide-y divide-white/5">
                                <!-- Inserido via JS -->
                            </tbody>
                        </table>
                    </div>
                </div>

            </section>


            <!-- ===================================================================================== -->
            <!-- TELA 2: GESTÃO DE CLIENTES (TABELA DOS 70 CLIENTES, FILTROS NOME/TEL/CPF, CRUD) -->
            <!-- ===================================================================================== -->
            <section id="telaClientes" class="hidden p-3 sm:p-6 lg:p-7 flex flex-col gap-4 flex-1">
                
                <!-- Cabeçalho da Gestão de Clientes -->
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                    <div>
                        <h2 class="text-lg sm:text-2xl font-bold text-white tracking-tight flex items-center gap-2">
                            <span>Gestão de Clientes</span>
                            <span id="badgeTotalTopo" class="text-xs font-bold text-brand-primary bg-brand-primary/10 px-2.5 py-0.5 rounded-full border border-brand-primary/20">70 Clientes</span>
                        </h2>
                        <p class="text-xs sm:text-sm text-content-secondary">
                            Base oficial sincronizada com histórico de pedidos e fidelidade.
                        </p>
                    </div>

                    <!-- Botões de Ação Global -->
                    <div class="flex items-center gap-2 self-start sm:self-auto flex-wrap">
                        <!-- Status de Sincronização com o Arquivo no Disco -->
                        <button 
                            onclick="abrirModalSincronizacao()"
                            id="btnStatusSyncTop"
                            title="Clique para ver o status de conexão com o arquivo clientes.json no disco"
                            class="h-9 px-3 rounded-full bg-surface-card hover:bg-white/10 border border-white/10 text-xs font-semibold flex items-center gap-2 transition-gourmet">
                            <span id="topSyncDot" class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                            <span id="topSyncText" class="text-white font-mono text-[11px]">clientes.json</span>
                        </button>

                        <!-- Forçar Sincronização / Gravar no Disco -->
                        <button 
                            onclick="forcarSincronizacaoDisco()"
                            id="btnSalvarDisco"
                            title="Gravar agora todos os clientes no arquivo clientes.json do computador"
                            class="h-9 px-3 rounded-full bg-emerald-500/15 hover:bg-emerald-500/25 border border-emerald-500/40 text-emerald-400 text-xs font-bold flex items-center gap-1.5 transition-gourmet shadow-sm">
                            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/></svg>
                            <span>Gravar em clientes.json</span>
                        </button>

                        <!-- Vincular Diretamente via Navegador (File System Access API) -->
                        <button 
                            onclick="vincularArquivoClientes()"
                            id="btnVincularDirect"
                            title="Conectar o navegador diretamente ao arquivo clientes.json sem precisar de terminal"
                            class="h-9 px-3 rounded-full bg-surface-card hover:bg-white/10 border border-white/10 text-xs font-semibold text-content-secondary hover:text-white hidden sm:flex items-center gap-1.5 transition-gourmet">
                            <svg class="w-3.5 h-3.5 text-blue-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
                            <span>Vincular Arquivo</span>
                        </button>

                        <!-- Importar JSON -->
                        <label 
                            title="Importar clientes de arquivo JSON"
                            class="h-9 px-3 rounded-full bg-surface-card hover:bg-white/10 border border-white/10 text-xs font-semibold text-content-secondary hover:text-white flex items-center gap-1.5 cursor-pointer transition-gourmet">
                            <svg class="w-3.5 h-3.5 text-emerald-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                            <span class="hidden md:inline">Importar</span>
                            <input type="file" id="importJsonInput" accept=".json" class="hidden" />
                        </label>

                        <!-- Exportar JSON -->
                        <button 
                            id="exportJsonBtn"
                            title="Baixar clientes.json atualizado"
                            class="h-9 px-3 rounded-full bg-surface-card hover:bg-white/10 border border-white/10 text-xs font-semibold text-content-secondary hover:text-white flex items-center gap-1.5 transition-gourmet">
                            <svg class="w-3.5 h-3.5 text-amber-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                            <span class="hidden md:inline">Exportar</span>
                        </button>

                        <!-- Botão Adicionar Cliente -->
                        <button 
                            onclick="abrirModalCliente()"
                            class="h-9 px-4 rounded-full bg-brand-primary hover:bg-brand-hover text-white text-xs font-bold flex items-center gap-1.5 shadow-btn-glow transition-gourmet">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
                            <span>Adicionar Cliente</span>
                        </button>
                    </div>
                </div>

                <!-- BARRA DE FILTROS DE BUSCA (POR NOME, TELEFONE OU CPF - Requisito explícito) -->
                <div class="bg-surface-card p-3 sm:p-4 rounded-card border border-white/5 space-y-3">
                    
                    <!-- Linha 1: Input de Busca com Campo Específico -->
                    <div class="flex flex-col md:flex-row gap-2.5 items-stretch md:items-center">
                        
                        <!-- Barra de Pesquisa Geral -->
                        <div class="relative flex-1">
                            <input 
                                type="text" 
                                id="searchInput"
                                placeholder="Digite para buscar clientes..." 
                                class="w-full h-10 pl-10 pr-9 rounded-full bg-surface-input border border-white/10 text-white placeholder-content-muted text-xs sm:text-sm focus:outline-none focus:border-brand-primary focus:ring-1 focus:ring-brand-primary transition-gourmet"
                            />
                            <div class="absolute left-3.5 top-1/2 -translate-y-1/2 text-content-muted pointer-events-none">
                                <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
                            </div>
                            <button id="clearSearchBtn" class="hidden absolute right-3 top-1/2 -translate-y-1/2 text-content-muted hover:text-white p-1" title="Limpar busca">
                                <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
                            </button>
                        </div>

                        <!-- Filtro por Campo: Nome, Telefone ou CPF -->
                        <div class="flex items-center gap-1.5 p-1 rounded-full bg-surface-input border border-white/10 shrink-0 overflow-x-auto text-xs">
                            <button class="tipo-busca-tab active px-3 py-1 rounded-full font-semibold bg-brand-primary text-white transition-gourmet" data-tipo="todos">
                                Todos
                            </button>
                            <button class="tipo-busca-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet" data-tipo="nome">
                                Nome
                            </button>
                            <button class="tipo-busca-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet" data-tipo="telefone">
                                Telefone
                            </button>
                            <button class="tipo-busca-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet" data-tipo="cpf">
                                CPF
                            </button>
                        </div>

                    </div>

                    <!-- Linha 2: Filtros de Segmento, Bairro e Ordenação -->
                    <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2.5 pt-1 border-t border-white/5 text-xs">
                        
                        <!-- Tabs de Promoção e Atividade -->
                        <div class="flex items-center gap-1.5 overflow-x-auto max-w-full">
                            <button class="filtro-promo-tab active px-3 py-1 rounded-full font-semibold bg-white/10 text-white transition-gourmet" data-promo="all">
                                Todos (<span id="countPromoAll">0</span>)
                            </button>
                            <button class="filtro-promo-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet" data-promo="sim">
                                Aceitam Promoções 🔥 (<span id="countPromoSim">0</span>)
                            </button>
                            <button class="filtro-promo-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet" data-promo="nao">
                                Sem Promoções (<span id="countPromoNao">0</span>)
                            </button>
                            <button class="filtro-promo-tab px-3 py-1 rounded-full font-medium text-amber-300 hover:text-white transition-gourmet" data-promo="com-pedidos">
                                Com Pedidos ⭐ (<span id="countComPedidos">0</span>)
                            </button>
                        </div>

                        <!-- Bairros e Ordenação -->
                        <div class="flex items-center gap-2 w-full sm:w-auto justify-end">
                            <select id="selectFiltroBairro" class="h-8 px-2.5 rounded-full bg-surface-input border border-white/10 text-content-secondary hover:text-white focus:outline-none focus:border-brand-primary transition-gourmet text-xs">
                                <option value="">Todos os Bairros</option>
                            </select>

                            <select id="selectOrdenacao" class="h-8 px-2.5 rounded-full bg-surface-input border border-white/10 text-content-secondary hover:text-white focus:outline-none focus:border-brand-primary transition-gourmet text-xs">
                                <option value="recentes">Mais Recentes</option>
                                <option value="nome-asc">Nome (A - Z)</option>
                                <option value="mais-pedidos">Mais Pedidos</option>
                                <option value="maior-gasto">Maior Faturamento</option>
                                <option value="bairro">Por Bairro</option>
                            </select>
                        </div>

                    </div>

                </div>

                <!-- TABELA DE CLIENTES (Visualização Desktop de Alta Densidade) -->
                <div class="hidden md:block flex-1 bg-surface-card rounded-card border border-white/5 overflow-hidden">
                    <div class="overflow-x-auto">
                        <table class="w-full text-left border-collapse">
                            <thead>
                                <tr class="bg-[#262626] text-content-secondary text-[11px] font-bold uppercase tracking-wider border-b border-white/5">
                                    <th class="py-3 px-4">Cliente</th>
                                    <th class="py-3 px-4">CPF</th>
                                    <th class="py-3 px-4">Telefone</th>
                                    <th class="py-3 px-4">Bairro</th>
                                    <th class="py-3 px-4">Consumo (pedidos.json)</th>
                                    <th class="py-3 px-4">Promoções</th>
                                    <th class="py-3 px-4 text-right">Ações</th>
                                </tr>
                            </thead>
                            <tbody id="clientesTableDesktopBody" class="divide-y divide-white/5 text-xs">
                                <!-- Inserido via JS -->
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- CARDS DE CLIENTES DE ALTA DENSIDADE (Visualização Mobile) -->
                <div id="clientesCardsMobileContainer" class="md:hidden space-y-2.5">
                    <!-- Inserido via JS -->
                </div>

                <!-- Estado Vazio (Empty State) -->
                <div id="clientesEmptyState" class="hidden py-12 flex flex-col items-center justify-center text-center px-4 bg-surface-card rounded-card border border-white/5">
                    <div class="w-12 h-12 rounded-full bg-surface-input flex items-center justify-center text-content-muted mb-3">
                        <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
                    </div>
                    <h4 class="text-sm font-bold text-white mb-1">Nenhum cliente encontrado</h4>
                    <p class="text-xs text-content-secondary max-w-xs mb-3">
                        Não encontramos clientes com os filtros ou termo pesquisado.
                    </p>
                    <button onclick="limparFiltrosDeBusca()" class="px-3.5 py-1.5 rounded-full bg-white/10 hover:bg-white/20 text-white text-xs font-semibold transition-gourmet">
                        Limpar Filtros
                    </button>
                </div>

                <!-- Rodapé da Tabela -->
                <div class="flex items-center justify-between text-[11px] text-content-muted px-1">
                    <span id="labelContadorClientes">Mostrando 0 de 70 clientes</span>
                    <span>Alta densidade • Responsivo</span>
                </div>

            </section>

        </main>

    </div>


    <!-- ========================================================================================= -->
    
    <!-- ========================================================================================= -->
    <!-- MODAL 4: SINCRONIZAÇÃO EM TEMPO REAL COM O ARQUIVO clientes.json NO DISCO -->
    <!-- ========================================================================================= -->
    <div id="modalSincronizacao" class="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-3 sm:p-4 hidden">
        <div class="bg-surface-card border border-white/10 rounded-panel max-w-lg w-full p-5 sm:p-6 shadow-2xl relative animate-in fade-in zoom-in duration-150 max-h-[95vh] overflow-y-auto">
            
            <div class="flex items-center justify-between pb-3 border-b border-white/10 mb-4">
                <div class="flex items-center gap-2.5">
                    <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center">
                        <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/></svg>
                    </div>
                    <div>
                        <h3 class="text-sm sm:text-base font-bold text-white">Sincronização com clientes.json</h3>
                        <p class="text-[11px] text-content-secondary">Gravação de alterações diretamente no disco</p>
                    </div>
                </div>
                <button onclick="fecharModalSincronizacao()" class="w-8 h-8 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white flex items-center justify-center transition-gourmet">
                    <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
                </button>
            </div>

            <div class="space-y-4 text-xs">
                
                <!-- Card de Status Atual -->
                <div id="syncStatusBox" class="p-3.5 rounded-xl bg-surface-input border border-emerald-500/30 flex flex-col gap-2">
                    <div class="flex items-center justify-between">
                        <span class="text-content-secondary font-semibold">Status da Conexão:</span>
                        <span id="modalSyncBadge" class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                            ● Servidor Ativo (Gravação em Tempo Real)
                        </span>
                    </div>
                    <p id="modalSyncExplanation" class="text-content-secondary text-[11px] leading-relaxed">
                        As alterações feitas no app são enviadas via API local e gravadas diretamente no arquivo físico <strong class="text-white font-mono">clientes.json</strong>.
                    </p>
                    <div class="pt-2 border-t border-white/5 flex items-center justify-between text-[10px] font-mono text-content-muted">
                        <span>Arquivo: clientes.json</span>
                        <span id="modalSyncCount">70 clientes carregados</span>
                    </div>
                </div>

                <!-- Ações de Sincronização Imediata -->
                <div class="space-y-2">
                    <p class="text-[11px] font-bold text-white uppercase tracking-wider">Ações Imediatas</p>
                    
                    <button 
                        onclick="forcarSincronizacaoDisco()" 
                        class="w-full h-10 rounded-xl bg-brand-primary hover:bg-brand-hover text-white font-bold flex items-center justify-center gap-2 shadow-btn-glow transition-gourmet">
                        <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/></svg>
                        <span>Gravar Todos os Clientes no clientes.json Agora</span>
                    </button>

                    <div class="grid grid-cols-2 gap-2">
                        <button 
                            onclick="recarregarDadosDoServidor()" 
                            class="h-9 rounded-xl bg-surface-input hover:bg-white/10 text-white font-semibold border border-white/10 flex items-center justify-center gap-1.5 transition-gourmet">
                            <svg class="w-3.5 h-3.5 text-amber-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 21h5v-5"/></svg>
                            <span>Recarregar do Disco</span>
                        </button>
                        <button 
                            onclick="vincularArquivoClientes()" 
                            class="h-9 rounded-xl bg-surface-input hover:bg-white/10 text-white font-semibold border border-white/10 flex items-center justify-center gap-1.5 transition-gourmet">
                            <svg class="w-3.5 h-3.5 text-blue-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
                            <span>Vincular Arquivo</span>
                        </button>
                    </div>
                </div>

                <!-- Orientações do Servidor Python -->
                <div class="p-3 rounded-xl bg-white/5 border border-white/5 space-y-1.5">
                    <p class="text-[11px] font-bold text-white flex items-center gap-1.5">
                        <span>💡 Como funciona a gravação em disco?</span>
                    </p>
                    <p class="text-[10px] text-content-secondary leading-relaxed">
                        Navegadores impedem que páginas web estáticas alterem arquivos no seu computador sem autorização. 
                        Com o servidor local (<code class="text-amber-400 font-mono">python server.py</code>) em execução em <strong class="text-white">http://localhost:8000</strong>, qualquer alteração (cadastrar, editar ou excluir) reflete <strong>imediatamente e automaticamente</strong> no arquivo <code class="text-white font-mono">clientes.json</code> no seu disco.
                    </p>
                </div>

            </div>

            <div class="pt-4 mt-4 border-t border-white/10 flex justify-end">
                <button onclick="fecharModalSincronizacao()" class="h-9 px-4 rounded-full bg-surface-input hover:bg-white/10 text-white font-semibold transition-gourmet">
                    Fechar
                </button>
            </div>

        </div>
    </div>

    <!-- MODAL 1: ADICIONAR / EDITAR CLIENTE (RESPONSIVO COM VALIDAÇÃO DE CPF DO validarCPF.py) -->
    <!-- ========================================================================================= -->
    <div id="modalFormCliente" class="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-3 sm:p-4 hidden">
        <div class="bg-surface-card border border-white/10 rounded-panel max-w-md w-full p-5 sm:p-6 shadow-2xl relative animate-in fade-in zoom-in duration-150 max-h-[95vh] overflow-y-auto">
            
            <!-- Cabeçalho do Modal -->
            <div class="flex items-center justify-between pb-3 border-b border-white/10 mb-4">
                <div>
                    <h3 id="modalFormTitle" class="text-sm sm:text-base font-bold text-white flex items-center gap-2">
                        <span class="w-2 h-2 rounded-full bg-brand-primary"></span>
                        Adicionar Cliente
                    </h3>
                    <p class="text-[11px] text-content-secondary">Preencha os dados do cliente para a base do restaurante</p>
                </div>
                <button onclick="fecharModalCliente()" class="w-8 h-8 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white flex items-center justify-center transition-gourmet">
                    <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
                </button>
            </div>

            <!-- Formulário -->
            <form id="clienteFormModal" class="space-y-3.5">
                <input type="hidden" id="formEditIndex" value="-1" />

                <!-- Nome -->
                <div>
                    <label for="formNome" class="block text-xs font-semibold text-content-secondary mb-1">
                        Nome Completo *
                    </label>
                    <div class="relative">
                        <input 
                            type="text" 
                            id="formNome" 
                            required
                            placeholder="Ex: Carlos Eduardo Silva" 
                            class="w-full h-10 pl-9 pr-3 rounded-xl bg-surface-input border border-white/10 text-white placeholder-content-muted text-xs focus:outline-none focus:border-brand-primary focus:ring-1 focus:ring-brand-primary transition-gourmet"
                        />
                        <div class="absolute left-3 top-1/2 -translate-y-1/2 text-content-muted">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
                        </div>
                    </div>
                </div>

                <!-- CPF (Com validador exato do validarCPF.py) -->
                <div>
                    <div class="flex items-center justify-between mb-1">
                        <label for="formCpf" class="text-xs font-semibold text-content-secondary">
                            CPF (Obrigatório) *
                        </label>
                        <span id="formCpfFeedback" class="text-[10px] font-mono text-content-muted">11 dígitos</span>
                    </div>
                    <div class="relative">
                        <input 
                            type="text" 
                            id="formCpf" 
                            required
                            maxlength="14"
                            placeholder="000.000.000-00" 
                            class="w-full h-10 pl-9 pr-8 rounded-xl bg-surface-input border border-white/10 font-mono text-white placeholder-content-muted text-xs focus:outline-none transition-gourmet"
                        />
                        <div class="absolute left-3 top-1/2 -translate-y-1/2 text-content-muted">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="20" height="14" x="2" y="5" rx="2"/><line x1="2" x2="22" y1="10" y2="10"/></svg>
                        </div>
                        <div id="formCpfIcon" class="absolute right-3 top-1/2 -translate-y-1/2"></div>
                    </div>
                </div>

                <!-- Telefone -->
                <div>
                    <label for="formTelefone" class="block text-xs font-semibold text-content-secondary mb-1">
                        Telefone / WhatsApp *
                    </label>
                    <div class="relative">
                        <input 
                            type="text" 
                            id="formTelefone" 
                            required
                            maxlength="15"
                            placeholder="(11) 99999-9999" 
                            class="w-full h-10 pl-9 pr-3 rounded-xl bg-surface-input border border-white/10 font-mono text-white placeholder-content-muted text-xs focus:outline-none focus:border-brand-primary focus:ring-1 focus:ring-brand-primary transition-gourmet"
                        />
                        <div class="absolute left-3 top-1/2 -translate-y-1/2 text-content-muted">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
                        </div>
                    </div>
                </div>

                <!-- Bairro -->
                <div>
                    <label for="formBairro" class="block text-xs font-semibold text-content-secondary mb-1">
                        Bairro de Entrega *
                    </label>
                    <div class="relative">
                        <input 
                            type="text" 
                            id="formBairro" 
                            required
                            list="listaSugestaoBairros"
                            placeholder="Ex: Copacabana, Tijuca, Méier..." 
                            class="w-full h-10 pl-9 pr-3 rounded-xl bg-surface-input border border-white/10 text-white placeholder-content-muted text-xs focus:outline-none focus:border-brand-primary focus:ring-1 focus:ring-brand-primary transition-gourmet"
                        />
                        <datalist id="listaSugestaoBairros">
                            <option value="Tijuca"></option>
                            <option value="Vila Isabel"></option>
                            <option value="Ipanema"></option>
                            <option value="Méier"></option>
                            <option value="Copacabana"></option>
                            <option value="Leblon"></option>
                            <option value="Botafogo"></option>
                            <option value="Barra da Tijuca"></option>
                            <option value="Centro"></option>
                        </datalist>
                        <div class="absolute left-3 top-1/2 -translate-y-1/2 text-content-muted">
                            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>
                        </div>
                    </div>
                </div>

                <!-- Switch Receber Promoções -->
                <div class="p-3 rounded-xl bg-surface-input border border-white/5 flex items-center justify-between">
                    <div>
                        <p class="text-xs font-bold text-white">Receber Promoções?</p>
                        <p class="text-[10px] text-content-secondary">Permitir envio de cupons via WhatsApp</p>
                    </div>
                    <label class="relative inline-flex items-center cursor-pointer">
                        <input type="checkbox" id="formCheckPromo" class="sr-only peer" checked>
                        <div class="w-10 h-5 bg-black/40 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all peer-checked:bg-brand-primary"></div>
                    </label>
                </div>

                <!-- Botões do Modal -->
                <div class="flex items-center gap-2 pt-3">
                    <button 
                        type="button" 
                        onclick="fecharModalCliente()" 
                        class="flex-1 h-10 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white text-xs font-semibold transition-gourmet">
                        Cancelar
                    </button>
                    <button 
                        type="submit" 
                        id="formSubmitBtn"
                        class="flex-1 h-10 rounded-full bg-brand-primary hover:bg-brand-hover text-white text-xs font-bold shadow-btn-glow transition-gourmet flex items-center justify-center gap-1.5">
                        <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/></svg>
                        <span>Salvar Cliente</span>
                    </button>
                </div>
            </form>

        </div>
    </div>


    <!-- ========================================================================================= -->
    <!-- MODAL 2: VISUALIZAR CLIENTE (FICHA / COMANDA GOURMET COM HISTÓRICO DE PEDIDOS) -->
    <!-- ========================================================================================= -->
    <div id="modalVisualizarCliente" class="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-3 sm:p-4 hidden">
        <div class="bg-surface-card border border-white/10 rounded-panel max-w-sm sm:max-w-md w-full p-4 sm:p-6 shadow-2xl relative animate-in fade-in zoom-in duration-150 max-h-[95vh] overflow-y-auto">
            
            <!-- Ticket Gourmet (DESIGN.md Seção 5.7) -->
            <div class="ticket-wrapper p-4 sm:p-5 border border-white/10 shadow-lg text-white">
                
                <!-- Cabeçalho do Ticket -->
                <div class="flex items-start justify-between pb-2.5 border-b border-white/10">
                    <div>
                        <span class="text-[9px] font-mono tracking-widest text-brand-primary uppercase">Restaurante Sapore</span>
                        <h4 class="text-xs sm:text-sm font-bold text-white">Comanda Digital & Fidelidade</h4>
                    </div>
                    <span id="viewBadgePromo" class="px-2 py-0.5 rounded-full text-[9px] font-bold bg-semantic-completed text-white">
                        PROMOÇÕES ATIVAS
                    </span>
                </div>

                <!-- Avatar e Nome do Cliente -->
                <div class="pt-3 pb-2 text-center">
                    <div id="viewAvatar" class="w-14 h-14 mx-auto rounded-full bg-gradient-to-tr from-[#FF4B2B] to-[#FFA000] flex items-center justify-center text-lg font-bold text-white shadow-md mb-2">
                        --
                    </div>
                    <h3 id="viewNome" class="text-base sm:text-lg font-bold text-white tracking-tight">Nome do Cliente</h3>
                    <p id="viewBairro" class="text-xs text-content-secondary">Bairro de Entrega</p>
                </div>

                <!-- Detalhes do Cliente -->
                <div class="space-y-1.5 py-2.5 text-xs bg-black/25 p-3 rounded-xl border border-white/5 my-2">
                    <div class="flex justify-between items-center">
                        <span class="text-content-secondary">CPF Registrado:</span>
                        <span id="viewCpf" class="font-mono font-semibold text-white">000.000.000-00</span>
                    </div>
                    <div class="flex justify-between items-center">
                        <span class="text-content-secondary">Telefone / WhatsApp:</span>
                        <span id="viewTelefone" class="font-mono font-semibold text-white">(00) 00000-0000</span>
                    </div>
                    <div class="flex justify-between items-center">
                        <span class="text-content-secondary">Origem no Sistema:</span>
                        <span id="viewFonte" class="px-1.5 py-0.5 rounded bg-white/10 text-[9px] uppercase font-mono text-white">sistema</span>
                    </div>
                </div>

                <!-- Consumo Real do Cliente (Cruzado com pedidos.json) -->
                <div class="bg-surface-input p-3 rounded-xl border border-white/5 my-2">
                    <span class="text-[10px] font-bold text-amber-400 uppercase tracking-wider block mb-1">Histórico em pedidos.json</span>
                    <div class="grid grid-cols-3 gap-2 text-center">
                        <div>
                            <span class="text-[10px] text-content-muted block">Pedidos</span>
                            <span id="viewTotalPedidosCliente" class="font-bold text-white font-mono text-xs sm:text-sm">0</span>
                        </div>
                        <div>
                            <span class="text-[10px] text-content-muted block">Gasto Total</span>
                            <span id="viewGastoTotalCliente" class="font-bold text-emerald-400 font-mono text-xs sm:text-sm">R$ 0,00</span>
                        </div>
                        <div>
                            <span class="text-[10px] text-content-muted block">Ticket Médio</span>
                            <span id="viewTicketMedioCliente" class="font-bold text-white font-mono text-xs sm:text-sm">R$ 0,00</span>
                        </div>
                    </div>

                    <!-- Lista de Pedidos Deste Cliente -->
                    <div id="viewHistoricoPedidosContainer" class="mt-2.5 pt-2 border-t border-white/5 text-[11px] space-y-1 max-h-28 overflow-y-auto">
                        <!-- Inserido dinamicamente -->
                    </div>
                </div>

                <!-- Ticket Perforation Divider (Recorte Perfurado do DESIGN.md) -->
                <div class="ticket-perforation-divider">
                    <div class="ticket-cutout-left"></div>
                    <div class="ticket-line"></div>
                    <div class="ticket-cutout-right"></div>
                </div>

                <!-- Cupom Promocional -->
                <div class="pt-1">
                    <label class="block text-[9px] uppercase font-bold text-content-muted tracking-wider mb-1">
                        Cupom Exclusivo para o Cliente
                    </label>
                    <div class="flex items-center gap-2 bg-surface-input p-1 rounded-full border border-white/10">
                        <div id="viewCupomCode" class="flex-1 pl-3 font-mono text-xs text-amber-300 font-bold tracking-wider">
                            SAPORE-VIP15
                        </div>
                        <button 
                            id="viewBtnCopiarCupom" 
                            class="h-7 px-3 rounded-full bg-white/10 hover:bg-brand-primary text-white text-[10px] font-bold transition-gourmet">
                            Copiar
                        </button>
                    </div>
                </div>

            </div>

            <!-- Botões de Ação na Visualização -->
            <div class="mt-4 space-y-2">
                <!-- Enviar WhatsApp -->
                <a 
                    id="viewBtnWhatsapp" 
                    href="#" 
                    target="_blank"
                    class="w-full h-10 rounded-full bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs flex items-center justify-center gap-2 transition-gourmet shadow-md">
                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.816 9.816 0 0 0 12.04 2m.01 1.67c2.2 0 4.26.86 5.82 2.42a8.225 8.225 0 0 1 2.41 5.83c0 4.54-3.7 8.24-8.24 8.24-1.42 0-2.82-.37-4.06-1.07l-.29-.17-3.12.82.83-3.04-.19-.3a8.212 8.212 0 0 1-1.26-4.48c0-4.54 3.7-8.24 8.24-8.24m4.52 11.64c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.02-1.25-.75-.67-1.26-1.5-1.41-1.75-.15-.25-.02-.39.11-.51.11-.11.25-.29.38-.44.12-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.78 2.71 4.31 3.8 2.53 1.09 2.53.73 2.99.69.45-.04 1.47-.6 1.68-1.18.21-.59.21-1.09.15-1.19-.07-.1-.23-.17-.48-.29z"/></svg>
                    <span>Conversar no WhatsApp</span>
                </a>

                <div class="flex items-center gap-2">
                    <button 
                        id="viewBtnEditar" 
                        class="flex-1 h-9 rounded-full bg-surface-card hover:bg-white/10 text-amber-300 font-semibold text-xs border border-white/10 flex items-center justify-center gap-1.5 transition-gourmet">
                        <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></svg>
                        <span>Editar</span>
                    </button>
                    <button 
                        onclick="fecharModalVisualizar()" 
                        class="flex-1 h-9 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white font-semibold text-xs transition-gourmet">
                        Fechar
                    </button>
                </div>
            </div>

        </div>
    </div>


    <!-- ========================================================================================= -->
    <!-- MODAL 3: CONFIRMAÇÃO DE EXCLUSÃO -->
    <!-- ========================================================================================= -->
    <div id="modalExclusao" class="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-3 sm:p-4 hidden">
        <div class="bg-surface-card border border-white/10 rounded-panel max-w-sm w-full p-5 sm:p-6 text-center shadow-2xl relative animate-in fade-in zoom-in duration-150">
            <div class="w-12 h-12 rounded-full bg-semantic-cancelled/20 text-semantic-cancelled flex items-center justify-center mx-auto mb-3">
                <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/><line x1="10" y1="11" x2="10" y2="17"/><line x1="14" y1="11" x2="14" y2="17"/></svg>
            </div>
            
            <h4 class="text-base font-bold text-white mb-1">Confirmar Exclusão?</h4>
            <p class="text-xs text-content-secondary mb-4 leading-relaxed">
                Deseja excluir o cliente <strong id="modalExcluirNome" class="text-white">--</strong>? Esta ação removerá o registro da base de dados.
            </p>

            <div class="flex items-center gap-2">
                <button onclick="fecharModalExclusao()" class="flex-1 h-9 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white text-xs font-semibold transition-gourmet">
                    Cancelar
                </button>
                <button id="btnConfirmarExclusao" class="flex-1 h-9 rounded-full bg-semantic-cancelled hover:bg-red-700 text-white text-xs font-bold transition-gourmet shadow-md shadow-red-900/40">
                    Sim, Excluir
                </button>
            </div>
        </div>
    </div>


    <!-- ========================================================================================= -->
    <!-- TOAST NOTIFICATIONS CONTAINER -->
    <!-- ========================================================================================= -->
    <div id="toastContainer" class="fixed bottom-4 right-4 z-50 space-y-2 pointer-events-none max-w-xs sm:max-w-sm w-full"></div>


    <!-- ========================================================================================= -->
    <!-- JAVASCRIPT: SPA DE 2 TELAS, INTEGRAÇÃO COM pedidos.json E clientes.json -->
    <!-- ========================================================================================= -->
    <script>
        /**
         * Sapore Gourmet — Sistema Oficial Integrado
         * Base de Clientes (70 itens): clientes.json
         * Base de Pedidos (160 itens): pedidos.json
         */

        const STORAGE_CLIENTES_KEY = "sapore_gourmet_clientes_v2";
        const STORAGE_PEDIDOS_KEY = "sapore_gourmet_pedidos_v2";

        // Bases Oficiais Embutidas
        const BASE_CLIENTES_PADRAO = ''' + clientes_json_str + ''';
        const BASE_PEDIDOS_PADRAO = ''' + pedidos_json_str + ''';

        // Estado da Aplicação
        let clientes = [];
        let pedidos = [];
        let telaAtiva = 'resumo';
        let tipoBusca = 'todos';
        let filtroPromo = 'all';
        let filtroBairro = '';
        let ordenacaoAtual = 'recentes';
        let clienteIndexParaExcluir = null;

        // =========================================================================
        // 1. VALIDAÇÃO DE CPF (100% IDÊNTICA AO validarCPF.py)
        // =========================================================================
        function validarCPF(cpf) {
            if (!cpf) return null;
            const numeros = String(cpf).replace(/\\D/g, "");
            if (numeros.length !== 11) return null;
            if (/^(\\d)\\1{10}$/.test(numeros)) return null;

            for (let posicao of [9, 10]) {
                let soma = 0;
                for (let i = 0; i < posicao; i++) {
                    soma += parseInt(numeros[i]) * (posicao + 1 - i);
                }
                const digito = ((soma * 10) % 11) % 10;
                if (digito !== parseInt(numeros[posicao])) {
                    return null;
                }
            }
            return numeros;
        }

        function formatarCPF(cpf) {
            const limpo = String(cpf).replace(/\\D/g, "").padStart(11, "0").slice(0, 11);
            return limpo.replace(/(\\d{3})(\\d{3})(\\d{3})(\\d{2})/, "$1.$2.$3-$4");
        }

        function formatarTelefone(tel) {
            const d = String(tel).replace(/\\D/g, "");
            if (d.length === 11) {
                return d.replace(/(\\d{2})(\\d{5})(\\d{4})/, "($1) $2-$3");
            } else if (d.length === 10) {
                return d.replace(/(\\d{2})(\\d{4})(\\d{4})/, "($1) $2-$3");
            }
            return tel;
        }

        function formatarMoeda(valor) {
            return Number(valor || 0).toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        }

        // =========================================================================
        // 2. NAVEGAÇÃO ENTRE AS 2 TELAS
        // =========================================================================
        function navegarPara(tela) {
            telaAtiva = tela;
            const secResumo = document.getElementById("telaResumo");
            const secClientes = document.getElementById("telaClientes");
            const btnResumo = document.getElementById("navBtnResumo");
            const btnClientes = document.getElementById("navBtnClientes");

            if (tela === 'resumo') {
                secResumo.classList.remove("hidden");
                secClientes.classList.add("hidden");

                btnResumo.className = "nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-semibold text-xs sm:text-sm transition-gourmet bg-brand-primary text-white shadow-btn-glow";
                btnClientes.className = "nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-medium text-xs sm:text-sm text-content-secondary hover:text-white hover:bg-white/5 transition-gourmet";
                
                btnResumo.querySelector(".nav-indicator").classList.remove("hidden");
                btnClientes.querySelector(".nav-indicator").classList.add("hidden");

                atualizarTelaResumo();
            } else {
                secClientes.classList.remove("hidden");
                secResumo.classList.add("hidden");

                btnClientes.className = "nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-semibold text-xs sm:text-sm transition-gourmet bg-brand-primary text-white shadow-btn-glow";
                btnResumo.className = "nav-tab flex-1 lg:flex-none flex items-center justify-center lg:justify-between px-3.5 py-2.5 rounded-full lg:rounded-xl font-medium text-xs sm:text-sm text-content-secondary hover:text-white hover:bg-white/5 transition-gourmet";

                btnClientes.querySelector(".nav-indicator").classList.remove("hidden");
                btnResumo.querySelector(".nav-indicator").classList.add("hidden");

                renderizarClientes();
            }
        }

        // =========================================================================
        // 3. CARREGAMENTO E SINCRONIZAÇÃO EM TEMPO REAL COM O DISCO
        // =========================================================================
        let isServerOnline = false;
        let fileHandle = null;
        const SERVER_BASE_URL = window.location.protocol.startsWith("http") ? "" : "http://localhost:8000";

        async function verificarConexaoServidor() {
            try {
                const url = (SERVER_BASE_URL || "") + "/api/status";
                const res = await fetch(url, { cache: "no-store" });
                if (res.ok) {
                    const data = await res.json();
                    isServerOnline = true;
                    atualizarEstadoSincronizacao("servidor", data);
                    return true;
                }
            } catch (e) {
                // Servidor não respondeu
            }
            isServerOnline = false;
            if (fileHandle) {
                atualizarEstadoSincronizacao("arquivo");
            } else {
                atualizarEstadoSincronizacao("local");
            }
            return false;
        }

        function atualizarEstadoSincronizacao(modo, data) {
            const topDot = document.getElementById("topSyncDot");
            const topText = document.getElementById("topSyncText");
            const sideDot = document.getElementById("sidebarSyncDot");
            const sideSub = document.getElementById("sidebarSyncSubtitle");
            const modalBadge = document.getElementById("modalSyncBadge");
            const modalExp = document.getElementById("modalSyncExplanation");
            const modalCount = document.getElementById("modalSyncCount");

            if (modalCount) modalCount.innerText = `${clientes.length} clientes carregados`;

            if (modo === "servidor") {
                if (topDot) topDot.className = "w-2 h-2 rounded-full bg-emerald-400 animate-pulse";
                if (topText) topText.innerHTML = "clientes.json <span class='text-emerald-400 font-bold'>● Gravando</span>";
                if (sideDot) sideDot.className = "w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse shrink-0";
                if (sideSub) { sideSub.innerText = "Gravando em tempo real"; sideSub.className = "text-[9px] text-emerald-400 truncate"; }
                if (modalBadge) {
                    modalBadge.className = "px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30";
                    modalBadge.innerText = "● Servidor Ativo (Gravação em Tempo Real)";
                }
                if (modalExp) {
                    modalExp.innerHTML = "Conectado ao servidor local em <strong class='text-white font-mono'>http://localhost:8000</strong>. Todas as adições, edições e exclusões são gravadas diretamente no arquivo <strong class='text-emerald-400 font-mono'>clientes.json</strong> no disco.";
                }
            } else if (modo === "arquivo") {
                if (topDot) topDot.className = "w-2 h-2 rounded-full bg-blue-400";
                if (topText) topText.innerHTML = "clientes.json <span class='text-blue-400 font-bold'>● Vinculado</span>";
                if (sideDot) sideDot.className = "w-2.5 h-2.5 rounded-full bg-blue-400 shrink-0";
                if (sideSub) { sideSub.innerText = "Vinculado via navegador"; sideSub.className = "text-[9px] text-blue-400 truncate"; }
                if (modalBadge) {
                    modalBadge.className = "px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-500/20 text-blue-400 border border-blue-500/30";
                    modalBadge.innerText = "● Arquivo Vinculado (File System API)";
                }
                if (modalExp) {
                    modalExp.innerHTML = "O navegador está vinculado diretamente ao seu arquivo <strong class='text-blue-400 font-mono'>clientes.json</strong>. Alterações são salvas diretamente no disco com permissão do usuário.";
                }
            } else {
                if (topDot) topDot.className = "w-2 h-2 rounded-full bg-amber-400";
                if (topText) topText.innerHTML = "clientes.json <span class='text-amber-400 font-bold'>● Local</span>";
                if (sideDot) sideDot.className = "w-2.5 h-2.5 rounded-full bg-amber-400 shrink-0";
                if (sideSub) { sideSub.innerText = "Modo Local (Clique p/ sincronizar)"; sideSub.className = "text-[9px] text-amber-400 truncate"; }
                if (modalBadge) {
                    modalBadge.className = "px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/20 text-amber-400 border border-amber-500/30";
                    modalBadge.innerText = "● Modo Local / Navegador";
                }
                if (modalExp) {
                    modalExp.innerHTML = "Os dados estão salvos no armazenamento local do navegador. Para gravar diretamente no arquivo físico <strong class='text-white font-mono'>clientes.json</strong>, inicie o servidor com <code class='text-amber-400 font-mono'>python server.py</code> ou clique em <strong>Gravar em clientes.json</strong>.";
                }
            }
        }

        async function carregarDados() {
            try {
                const salvoClientes = localStorage.getItem(STORAGE_CLIENTES_KEY);
                if (salvoClientes) {
                    clientes = JSON.parse(salvoClientes);
                } else {
                    clientes = [...BASE_CLIENTES_PADRAO];
                    localStorage.setItem(STORAGE_CLIENTES_KEY, JSON.stringify(clientes));
                }

                const salvoPedidos = localStorage.getItem(STORAGE_PEDIDOS_KEY);
                if (salvoPedidos) {
                    pedidos = JSON.parse(salvoPedidos);
                } else {
                    pedidos = [...BASE_PEDIDOS_PADRAO];
                    localStorage.setItem(STORAGE_PEDIDOS_KEY, JSON.stringify(pedidos));
                }
            } catch (e) {
                console.error("Erro ao carregar dados do storage:", e);
                clientes = [...BASE_CLIENTES_PADRAO];
                pedidos = [...BASE_PEDIDOS_PADRAO];
            }

            // Testar se o servidor local está ativo
            const conectado = await verificarConexaoServidor();
            if (conectado) {
                try {
                    const r = await fetch((SERVER_BASE_URL || "") + "/api/clientes");
                    if (r.ok) {
                        const d = await r.json();
                        if (Array.isArray(d) && d.length > 0) {
                            clientes = d;
                            localStorage.setItem(STORAGE_CLIENTES_KEY, JSON.stringify(clientes));
                        }
                    }
                } catch (e) {
                    console.warn("Erro ao ler clientes do servidor:", e);
                }
            }

            // Manter verificação periódica de conexão com o servidor
            setInterval(verificarConexaoServidor, 5000);
        }

        async function salvarClientes(customMsg) {
            try {
                localStorage.setItem(STORAGE_CLIENTES_KEY, JSON.stringify(clientes));
            } catch (e) {
                console.error("Erro ao salvar clientes localmente:", e);
            }

            atualizarTelaResumo();
            renderizarClientes();

            // 1. Tentar salvar diretamente no arquivo via Servidor Local Python
            try {
                const url = (SERVER_BASE_URL || "") + "/api/sincronizar";
                const res = await fetch(url, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(clientes)
                });
                if (res.ok) {
                    isServerOnline = true;
                    atualizarEstadoSincronizacao("servidor");
                    mostrarToast(customMsg ? `${customMsg} (Gravado em clientes.json!)` : "Gravado com sucesso no arquivo clientes.json!", "sucesso");
                    return true;
                }
            } catch (e) {
                // Servidor offline ou inacessível
            }

            // 2. Tentar salvar diretamente via File System Access API
            if (fileHandle) {
                try {
                    const writable = await fileHandle.createWritable();
                    await writable.write(JSON.stringify(clientes, null, 2));
                    await writable.close();
                    atualizarEstadoSincronizacao("arquivo");
                    mostrarToast(customMsg ? `${customMsg} (Gravado no disco!)` : "Arquivo clientes.json atualizado no disco com sucesso!", "sucesso");
                    return true;
                } catch (e) {
                    console.warn("Falha ao salvar via File System API:", e);
                }
            }

            // 3. Fallback: Salvo no Navegador
            atualizarEstadoSincronizacao("local");
            if (customMsg) {
                mostrarToast(`${customMsg} (Salvo no navegador. Clique em 'Gravar em clientes.json' para gravar no disco)`, "info");
            }
            return false;
        }

        // Forçar gravação no disco
        async function forcarSincronizacaoDisco() {
            mostrarToast("Sincronizando com o arquivo clientes.json no disco...", "info");
            
            // 1. Tentar servidor
            try {
                const url = (SERVER_BASE_URL || "") + "/api/sincronizar";
                const res = await fetch(url, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(clientes)
                });
                if (res.ok) {
                    isServerOnline = true;
                    atualizarEstadoSincronizacao("servidor");
                    mostrarToast("✅ SUCESSO! 100% dos clientes gravados diretamente no arquivo clientes.json no disco!", "sucesso");
                    return;
                }
            } catch (e) {}

            // 2. Tentar File Handle
            if (fileHandle) {
                try {
                    const writable = await fileHandle.createWritable();
                    await writable.write(JSON.stringify(clientes, null, 2));
                    await writable.close();
                    atualizarEstadoSincronizacao("arquivo");
                    mostrarToast("✅ Arquivo clientes.json atualizado no disco via navegador!", "sucesso");
                    return;
                } catch (e) {}
            }

            // 3. Se não tem servidor rodando nem arquivo vinculado, oferece vincular ou baixa o arquivo
            mostrarToast("Servidor offline. Abrindo seletor para vincular clientes.json ou baixar...", "alerta");
            if (window.showOpenFilePicker) {
                await vincularArquivoClientes();
            } else {
                document.getElementById("exportJsonBtn").click();
            }
        }

        // Vincular arquivo diretamente via File System Access API
        async function vincularArquivoClientes() {
            if (!window.showOpenFilePicker) {
                alert("Seu navegador não suporta a File System Access API direta. Utilize 'python server.py' para sincronização automática em tempo real.");
                return;
            }
            try {
                const [handle] = await window.showOpenFilePicker({
                    types: [{
                        description: "Arquivo JSON de Clientes (clientes.json)",
                        accept: { "application/json": [".json"] }
                    }],
                    multiple: false
                });

                const opt = { mode: "readwrite" };
                if (await handle.queryPermission(opt) !== "granted") {
                    if (await handle.requestPermission(opt) !== "granted") {
                        mostrarToast("Permissão de gravação negada para o arquivo.", "erro");
                        return;
                    }
                }

                fileHandle = handle;

                // Gravar o estado atual no arquivo selecionado
                const writable = await fileHandle.createWritable();
                await writable.write(JSON.stringify(clientes, null, 2));
                await writable.close();

                atualizarEstadoSincronizacao("arquivo");
                mostrarToast("Arquivo clientes.json vinculado com sucesso! As alterações agora gravam direto no disco.", "sucesso");
                fecharModalSincronizacao();
            } catch (e) {
                if (e.name !== "AbortError") {
                    console.error("Erro ao vincular arquivo:", e);
                    mostrarToast("Erro ao vincular arquivo: " + e.message, "erro");
                }
            }
        }

        // Recarregar dados do servidor / disco
        async function recarregarDadosDoServidor() {
            try {
                const url = (SERVER_BASE_URL || "") + "/api/clientes";
                const res = await fetch(url, { cache: "no-store" });
                if (res.ok) {
                    const dados = await res.json();
                    if (Array.isArray(dados)) {
                        clientes = dados;
                        localStorage.setItem(STORAGE_CLIENTES_KEY, JSON.stringify(clientes));
                        renderizarClientes();
                        atualizarTelaResumo();
                        mostrarToast(`Recarregados ${clientes.length} clientes do disco!`, "sucesso");
                        fecharModalSincronizacao();
                        return;
                    }
                }
            } catch (e) {}
            mostrarToast("Não foi possível recarregar do servidor.", "erro");
        }

        function abrirModalSincronizacao() {
            verificarConexaoServidor();
            document.getElementById("modalSincronizacao").classList.remove("hidden");
        }

        function fecharModalSincronizacao() {
            document.getElementById("modalSincronizacao").classList.add("hidden");
        }

        // Auxiliar: Mapa de pedidos por CPF
        function obterPedidosPorCpf() {
            const mapa = {};
            pedidos.forEach(p => {
                const cpf = String(p.cpf_cliente || "").replace(/\\D/g, "");
                if (!mapa[cpf]) mapa[cpf] = [];
                mapa[cpf].push(p);
            });
            return mapa;
        }

        // =========================================================================
        // 4. ATUALIZAÇÃO DA TELA 1: RESUMO DO RESTAURANTE (BASE REAL)
        // =========================================================================
        function atualizarTelaResumo() {
            const totalPedidos = pedidos.length;
            const totalClientes = clientes.length;

            const totalFaturamento = pedidos.reduce((acc, p) => acc + (Number(p.total) || 0), 0);
            const ticketMedio = totalPedidos > 0 ? (totalFaturamento / totalPedidos) : 0;

            // Tipos de Pedidos
            const tipos = { mesa: 0, delivery: 0, 'balcão': 0 };
            pedidos.forEach(p => {
                const t = (p.tipo || "").toLowerCase();
                if (tipos[t] !== undefined) tipos[t]++;
            });

            const pctMesa = totalPedidos > 0 ? ((tipos['mesa'] / totalPedidos) * 100).toFixed(1) : 0;
            const pctDelivery = totalPedidos > 0 ? ((tipos['delivery'] / totalPedidos) * 100).toFixed(1) : 0;
            const pctBalcao = totalPedidos > 0 ? ((tipos['balcão'] / totalPedidos) * 100).toFixed(1) : 0;

            // Clientes Promoção
            const comPromo = clientes.filter(c => c.aceita_promocoes).length;
            const pctPromo = totalClientes > 0 ? Math.round((comPromo / totalClientes) * 100) : 0;

            // Cruzamento de Clientes com Pedidos
            const pedidosPorCpf = obterPedidosPorCpf();
            const clientesCompras = clientes.filter(c => {
                const cpfLimpo = String(c.cpf || "").replace(/\\D/g, "");
                return pedidosPorCpf[cpfLimpo] && pedidosPorCpf[cpfLimpo].length > 0;
            }).length;

            // Contagem de Pratos Populares (Top 5)
            const itensContagem = {};
            pedidos.forEach(p => {
                (p.itens || []).forEach(it => {
                    const nome = it.item || "Outro";
                    itensContagem[nome] = (itensContagem[nome] || 0) + (Number(it.quantidade) || 1);
                });
            });
            const topPratos = Object.entries(itensContagem).sort((a, b) => b[1] - a[1]).slice(0, 5);

            // Bairros
            const bairrosMap = {};
            clientes.forEach(c => {
                const b = (c.bairro || "Outros").trim();
                bairrosMap[b] = (bairrosMap[b] || 0) + 1;
            });
            const topBairros = Object.entries(bairrosMap).sort((a, b) => b[1] - a[1]);

            // Atualiza KPIs
            document.getElementById("kpiTotalPedidos").innerText = totalPedidos;
            document.getElementById("kpiSubPedidos").innerText = `${tipos['delivery']} delivery • ${tipos['mesa']} mesa • ${tipos['balcão']} balcão`;

            document.getElementById("kpiTotalClientes").innerText = totalClientes;
            document.getElementById("kpiSubClientes").innerText = `${comPromo} aceitam promoções (${pctPromo}%)`;

            document.getElementById("kpiTicketMedio").innerText = formatarMoeda(ticketMedio);
            document.getElementById("kpiFaturamentoTotal").innerText = formatarMoeda(totalFaturamento);

            document.getElementById("statMesa").innerText = `${tipos['mesa']} (${pctMesa}%)`;
            document.getElementById("statDelivery").innerText = `${tipos['delivery']} (${pctDelivery}%)`;
            document.getElementById("statBalcao").innerText = `${tipos['balcão']} (${pctBalcao}%)`;

            document.getElementById("resumoPromoText").innerText = `${comPromo} de ${totalClientes} (${pctPromo}%)`;
            document.getElementById("resumoClientesCompraram").innerText = `${clientesCompras} clientes ativos com pedidos`;
            document.getElementById("resumoTotalBairrosBadge").innerText = `${topBairros.length} Bairros`;
            document.getElementById("footerDbStatus").innerText = `${totalClientes} Clientes • ${totalPedidos} Pedidos`;

            // Renderiza Top Pratos
            const containerPratos = document.getElementById("resumoTopPratos");
            if (containerPratos) {
                const maxQtd = topPratos.length > 0 ? topPratos[0][1] : 1;
                containerPratos.innerHTML = topPratos.map(([prato, qtd], idx) => {
                    const pct = Math.round((qtd / maxQtd) * 100);
                    return `
                        <div>
                            <div class="flex justify-between items-center text-[11px] mb-1">
                                <span class="text-white font-medium flex items-center gap-1.5">
                                    <span class="w-4 h-4 rounded-full bg-white/5 flex items-center justify-center text-[9px] font-bold text-amber-400 font-mono">${idx + 1}</span>
                                    ${prato}
                                </span>
                                <span class="text-content-secondary font-mono">${qtd} vendidos</span>
                            </div>
                            <div class="w-full h-1.5 rounded-full bg-surface-input overflow-hidden">
                                <div class="h-full bg-brand-primary rounded-full" style="width: ${pct}%"></div>
                            </div>
                        </div>
                    `;
                }).join("");
            }

            // Renderiza Top Bairros
            const containerBairros = document.getElementById("resumoTopBairros");
            if (containerBairros) {
                containerBairros.innerHTML = topBairros.slice(0, 4).map(([bairro, qtd]) => {
                    const pct = Math.round((qtd / totalClientes) * 100);
                    return `
                        <div>
                            <div class="flex justify-between text-[11px] mb-1">
                                <span class="text-white font-medium">${bairro}</span>
                                <span class="text-content-secondary font-mono">${qtd} clientes (${pct}%)</span>
                            </div>
                            <div class="w-full h-1.5 rounded-full bg-surface-input overflow-hidden">
                                <div class="h-full bg-amber-400 rounded-full" style="width: ${pct}%"></div>
                            </div>
                        </div>
                    `;
                }).join("");
            }

            // Renderiza Tabela de Últimos Pedidos
            const ultimosTbody = document.getElementById("ultimosPedidosTableBody");
            if (ultimosTbody) {
                const ultimosPedidos = [...pedidos].slice(-6).reverse();
                const mapaClientesPorCpf = {};
                clientes.forEach(c => {
                    mapaClientesPorCpf[String(c.cpf || "").replace(/\\D/g, "")] = c.nome;
                });

                ultimosTbody.innerHTML = ultimosPedidos.map(p => {
                    const cpf = String(p.cpf_cliente || "").replace(/\\D/g, "");
                    const nomeCliente = mapaClientesPorCpf[cpf] || `Cliente #${cpf.slice(0, 4)}...`;
                    const itensTexto = (p.itens || []).map(i => `${i.quantidade}x ${i.item}`).join(", ");

                    let badgeTipo = "bg-white/10 text-white";
                    if (p.tipo === "delivery") badgeTipo = "bg-brand-primary/20 text-brand-primary border border-brand-primary/30";
                    if (p.tipo === "mesa") badgeTipo = "bg-emerald-500/20 text-emerald-400 border border-emerald-500/30";
                    if (p.tipo === "balcão") badgeTipo = "bg-amber-500/20 text-amber-300 border border-amber-500/30";

                    return `
                        <tr class="hover:bg-surface-rowHover transition-gourmet">
                            <td class="py-2.5 px-3 font-mono font-bold text-white">#${p.id}</td>
                            <td class="py-2.5 px-3">
                                <p class="font-semibold text-white truncate max-w-[140px]">${nomeCliente}</p>
                                <span class="text-[10px] text-content-muted font-mono">${formatarCPF(p.cpf_cliente)}</span>
                            </td>
                            <td class="py-2.5 px-3 text-content-secondary">${p.unidade}</td>
                            <td class="py-2.5 px-3">
                                <span class="px-2 py-0.5 rounded-full text-[9px] uppercase font-bold ${badgeTipo}">
                                    ${p.tipo}
                                </span>
                            </td>
                            <td class="py-2.5 px-3 text-content-secondary truncate max-w-[180px]" title="${itensTexto}">
                                ${itensTexto}
                            </td>
                            <td class="py-2.5 px-3 font-mono font-bold text-emerald-400">
                                R$ ${formatarMoeda(p.total)}
                            </td>
                            <td class="py-2.5 px-3 font-mono text-content-muted text-[10px]">
                                ${p.data_hora}
                            </td>
                        </tr>
                    `;
                }).join("");
            }
        }

        // =========================================================================
        // 5. RENDERIZAÇÃO DA TELA 2: GESTÃO DE CLIENTES (70 CLIENTES)
        // =========================================================================
        function filtrarClientes() {
            const termo = document.getElementById("searchInput").value.toLowerCase().trim();
            const termoDigitos = termo.replace(/\\D/g, "");
            const pedidosPorCpf = obterPedidosPorCpf();

            return clientes.filter(cliente => {
                const cpfLimpo = String(cliente.cpf || "").replace(/\\D/g, "");
                const temPedidos = pedidosPorCpf[cpfLimpo] && pedidosPorCpf[cpfLimpo].length > 0;

                // Filtro por Promoções e Pedidos
                if (filtroPromo === 'sim' && !cliente.aceita_promocoes) return false;
                if (filtroPromo === 'nao' && cliente.aceita_promocoes) return false;
                if (filtroPromo === 'com-pedidos' && !temPedidos) return false;

                // Filtro por Bairro
                if (filtroBairro && cliente.bairro.toLowerCase() !== filtroBairro.toLowerCase()) return false;

                // Filtro Específico por Nome, Telefone ou CPF
                if (termo) {
                    const nomeMatch = cliente.nome.toLowerCase().includes(termo);
                    const telMatch = String(cliente.telefone || "").replace(/\\D/g, "").includes(termoDigitos || termo);
                    const cpfMatch = cpfLimpo.includes(termoDigitos || termo);

                    if (tipoBusca === 'nome') return nomeMatch;
                    if (tipoBusca === 'telefone') return telMatch;
                    if (tipoBusca === 'cpf') return cpfMatch;
                    return (nomeMatch || telMatch || cpfMatch || cliente.bairro.toLowerCase().includes(termo));
                }

                return true;
            });
        }

        function renderizarClientes() {
            let lista = filtrarClientes();
            const pedidosPorCpf = obterPedidosPorCpf();

            // Ordenação
            lista.sort((a, b) => {
                const cpfA = String(a.cpf || "").replace(/\\D/g, "");
                const cpfB = String(b.cpf || "").replace(/\\D/g, "");
                const pedidosA = pedidosPorCpf[cpfA] || [];
                const pedidosB = pedidosPorCpf[cpfB] || [];
                const gastoA = pedidosA.reduce((sum, p) => sum + (Number(p.total) || 0), 0);
                const gastoB = pedidosB.reduce((sum, p) => sum + (Number(p.total) || 0), 0);

                if (ordenacaoAtual === 'nome-asc') return a.nome.localeCompare(b.nome);
                if (ordenacaoAtual === 'bairro') return a.bairro.localeCompare(b.bairro);
                if (ordenacaoAtual === 'mais-pedidos') return pedidosB.length - pedidosA.length;
                if (ordenacaoAtual === 'maior-gasto') return gastoB - gastoA;
                return (b.cadastrado_em || "").localeCompare(a.cadastrado_em || "");
            });

            atualizarContadoresFiltros();
            document.getElementById("badgeTotalTopo").innerText = `${clientes.length} Clientes`;
            document.getElementById("labelContadorClientes").innerText = `Mostrando ${lista.length} de ${clientes.length} clientes`;

            const emptyState = document.getElementById("clientesEmptyState");
            const desktopTbody = document.getElementById("clientesTableDesktopBody");
            const mobileContainer = document.getElementById("clientesCardsMobileContainer");

            if (lista.length === 0) {
                emptyState.classList.remove("hidden");
                desktopTbody.innerHTML = "";
                mobileContainer.innerHTML = "";
                return;
            } else {
                emptyState.classList.add("hidden");
            }

            const gradientes = [
                "from-orange-500 to-rose-600",
                "from-amber-500 to-red-600",
                "from-emerald-500 to-teal-700",
                "from-purple-500 to-indigo-600",
                "from-rose-500 to-pink-600"
            ];

            // 1. Tabela Desktop de Alta Densidade
            desktopTbody.innerHTML = lista.map(cliente => {
                const indexReal = clientes.indexOf(cliente);
                const cpfLimpo = String(cliente.cpf || "").replace(/\\D/g, "");
                const pedidosCliente = pedidosPorCpf[cpfLimpo] || [];
                const totalGasto = pedidosCliente.reduce((acc, p) => acc + (Number(p.total) || 0), 0);
                const iniciais = cliente.nome.split(" ").map(p => p[0]).slice(0, 2).join("").toUpperCase();
                const gradiente = gradientes[Math.abs(indexReal) % gradientes.length];

                return `
                    <tr class="hover:bg-surface-rowHover transition-gourmet">
                        <td class="py-3 px-4">
                            <div class="flex items-center gap-3">
                                <div class="w-8 h-8 rounded-full bg-gradient-to-tr ${gradiente} flex items-center justify-center font-bold text-xs text-white shrink-0 shadow-sm">
                                    ${iniciais}
                                </div>
                                <div class="truncate max-w-[180px]">
                                    <p class="font-semibold text-white truncate text-xs sm:text-sm">${cliente.nome}</p>
                                    <span class="text-[10px] text-content-muted capitalize">${cliente.fonte || "sistema"}</span>
                                </div>
                            </div>
                        </td>
                        <td class="py-3 px-4">
                            <span class="inline-flex items-center gap-1 font-mono text-xs text-white bg-surface-input px-2.5 py-1 rounded-md border border-white/5">
                                <span class="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
                                ${formatarCPF(cliente.cpf)}
                            </span>
                        </td>
                        <td class="py-3 px-4 font-mono text-content-secondary text-xs">
                            <a href="https://wa.me/55${String(cliente.telefone).replace(/\\D/g, '')}" target="_blank" class="hover:text-emerald-400 inline-flex items-center gap-1.5" title="Conversar no WhatsApp">
                                ${formatarTelefone(cliente.telefone)}
                            </a>
                        </td>
                        <td class="py-3 px-4">
                            <span class="text-xs text-content-secondary font-medium px-2 py-0.5 rounded-full bg-white/5">
                                ${cliente.bairro}
                            </span>
                        </td>
                        <td class="py-3 px-4">
                            ${pedidosCliente.length > 0 
                                ? `<span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-amber-500/10 border border-amber-500/20 text-amber-300 font-mono text-[11px] font-bold">
                                    <span>${pedidosCliente.length} ped.</span>
                                    <span class="text-white">•</span>
                                    <span>R$ ${formatarMoeda(totalGasto)}</span>
                                   </span>`
                                : `<span class="text-[11px] text-content-muted font-mono">Sem pedidos</span>`
                            }
                        </td>
                        <td class="py-3 px-4">
                            ${cliente.aceita_promocoes 
                                ? `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-semantic-completed/20 text-emerald-400 border border-emerald-500/30">
                                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-400"></span> Aceita Promoções
                                   </span>`
                                : `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-semibold bg-white/5 text-content-muted">
                                    Inativo
                                   </span>`
                            }
                        </td>
                        <td class="py-3 px-4 text-right">
                            <div class="inline-flex items-center gap-1">
                                <button onclick="visualizarCliente(${indexReal})" title="Visualizar Ficha" class="w-8 h-8 rounded-full bg-surface-input hover:bg-white/10 text-content-secondary hover:text-white flex items-center justify-center transition-gourmet">
                                    <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
                                </button>
                                <button onclick="editarCliente(${indexReal})" title="Editar Cadastro" class="w-8 h-8 rounded-full bg-surface-input hover:bg-white/10 text-amber-400 hover:text-white flex items-center justify-center transition-gourmet">
                                    <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></svg>
                                </button>
                                <button onclick="solicitarExclusao(${indexReal})" title="Excluir Cliente" class="w-8 h-8 rounded-full bg-surface-input hover:bg-semantic-cancelled/30 text-content-muted hover:text-red-400 flex items-center justify-center transition-gourmet">
                                    <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/></svg>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            }).join("");

            // 2. Cards Mobile de Alta Densidade
            mobileContainer.innerHTML = lista.map(cliente => {
                const indexReal = clientes.indexOf(cliente);
                const cpfLimpo = String(cliente.cpf || "").replace(/\\D/g, "");
                const pedidosCliente = pedidosPorCpf[cpfLimpo] || [];
                const totalGasto = pedidosCliente.reduce((acc, p) => acc + (Number(p.total) || 0), 0);
                const iniciais = cliente.nome.split(" ").map(p => p[0]).slice(0, 2).join("").toUpperCase();
                const gradiente = gradientes[Math.abs(indexReal) % gradientes.length];

                return `
                    <div class="bg-surface-card p-3 rounded-xl border border-white/5 space-y-2.5">
                        <div class="flex items-center justify-between">
                            <div class="flex items-center gap-2.5 truncate">
                                <div class="w-8 h-8 rounded-full bg-gradient-to-tr ${gradiente} flex items-center justify-center font-bold text-xs text-white shrink-0 shadow-sm">
                                    ${iniciais}
                                </div>
                                <div class="truncate">
                                    <h4 class="font-bold text-white text-xs sm:text-sm truncate">${cliente.nome}</h4>
                                    <span class="text-[11px] text-content-secondary">${cliente.bairro}</span>
                                </div>
                            </div>
                            <div>
                                ${cliente.aceita_promocoes 
                                    ? `<span class="px-2 py-0.5 rounded-full text-[9px] font-bold bg-semantic-completed/20 text-emerald-400 border border-emerald-500/30">Promo 🔥</span>`
                                    : `<span class="px-2 py-0.5 rounded-full text-[9px] font-semibold bg-white/5 text-content-muted">Sem Promo</span>`
                                }
                            </div>
                        </div>

                        <div class="grid grid-cols-2 gap-2 text-xs bg-surface-input p-2 rounded-lg font-mono">
                            <div>
                                <span class="text-[10px] text-content-muted block">CPF</span>
                                <span class="text-white text-[11px]">${formatarCPF(cliente.cpf)}</span>
                            </div>
                            <div>
                                <span class="text-[10px] text-content-muted block">Telefone</span>
                                <span class="text-white text-[11px]">${formatarTelefone(cliente.telefone)}</span>
                            </div>
                        </div>

                        <!-- Badge de Consumo no Mobile -->
                        <div class="flex items-center justify-between text-xs pt-1">
                            <span class="text-content-muted text-[10px] font-mono">
                                ${pedidosCliente.length > 0 ? `${pedidosCliente.length} pedidos • R$ ${formatarMoeda(totalGasto)}` : 'Nenhum pedido'}
                            </span>
                            <div class="flex items-center gap-1.5">
                                <button onclick="visualizarCliente(${indexReal})" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-white/10 text-white text-[11px] font-semibold transition-gourmet">
                                    Ficha
                                </button>
                                <button onclick="editarCliente(${indexReal})" class="px-2.5 py-1 rounded-full bg-amber-500/10 hover:bg-amber-500/20 text-amber-300 text-[11px] font-semibold transition-gourmet">
                                    Editar
                                </button>
                                <button onclick="solicitarExclusao(${indexReal})" class="p-1.5 rounded-full bg-semantic-cancelled/10 hover:bg-semantic-cancelled/20 text-red-400 transition-gourmet">
                                    <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/></svg>
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            }).join("");
        }

        function atualizarContadoresFiltros() {
            const countAll = clientes.length;
            const countSim = clientes.filter(c => c.aceita_promocoes).length;
            const countNao = countAll - countSim;
            const pedidosPorCpf = obterPedidosPorCpf();
            const countComPedidos = clientes.filter(c => {
                const cpfLimpo = String(c.cpf || "").replace(/\\D/g, "");
                return pedidosPorCpf[cpfLimpo] && pedidosPorCpf[cpfLimpo].length > 0;
            }).length;

            document.getElementById("countPromoAll").innerText = countAll;
            document.getElementById("countPromoSim").innerText = countSim;
            document.getElementById("countPromoNao").innerText = countNao;
            document.getElementById("countComPedidos").innerText = countComPedidos;

            // Bairros
            const bairrosUnicos = Array.from(new Set(clientes.map(c => c.bairro.trim()).filter(Boolean))).sort();
            const select = document.getElementById("selectFiltroBairro");
            const atual = select.value;
            select.innerHTML = '<option value="">Todos os Bairros</option>';
            bairrosUnicos.forEach(b => {
                const opt = document.createElement("option");
                opt.value = b;
                opt.innerText = b;
                if (b === atual) opt.selected = true;
                select.appendChild(opt);
            });
        }

        function limparFiltrosDeBusca() {
            document.getElementById("searchInput").value = "";
            document.getElementById("clearSearchBtn").classList.add("hidden");
            tipoBusca = 'todos';
            filtroPromo = 'all';
            filtroBairro = '';
            document.getElementById("selectFiltroBairro").value = "";

            document.querySelectorAll(".tipo-busca-tab").forEach(b => {
                if (b.getAttribute("data-tipo") === 'todos') {
                    b.className = "tipo-busca-tab active px-3 py-1 rounded-full font-semibold bg-brand-primary text-white transition-gourmet";
                } else {
                    b.className = "tipo-busca-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet";
                }
            });

            document.querySelectorAll(".filtro-promo-tab").forEach(b => {
                if (b.getAttribute("data-promo") === 'all') {
                    b.className = "filtro-promo-tab active px-3 py-1 rounded-full font-semibold bg-white/10 text-white transition-gourmet";
                } else {
                    b.className = "filtro-promo-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet";
                }
            });

            renderizarClientes();
        }

        // =========================================================================
        // 6. MODAL ADICIONAR / EDITAR CLIENTE (COM VALIDAÇÃO DE CPF REAL)
        // =========================================================================
        function abrirModalCliente(cliente = null, index = -1) {
            const modal = document.getElementById("modalFormCliente");
            const title = document.getElementById("modalFormTitle");
            const btnText = document.getElementById("formSubmitBtn").querySelector("span");

            document.getElementById("formEditIndex").value = index;

            if (cliente && index >= 0) {
                title.innerHTML = `<span class="w-2 h-2 rounded-full bg-amber-400"></span> Editar Cliente`;
                btnText.innerText = "Atualizar Cadastro";
                document.getElementById("formNome").value = cliente.nome;
                document.getElementById("formCpf").value = formatarCPF(cliente.cpf);
                document.getElementById("formTelefone").value = formatarTelefone(cliente.telefone);
                document.getElementById("formBairro").value = cliente.bairro;
                document.getElementById("formCheckPromo").checked = cliente.aceita_promocoes;
            } else {
                title.innerHTML = `<span class="w-2 h-2 rounded-full bg-brand-primary"></span> Adicionar Cliente`;
                btnText.innerText = "Gravar Cliente";
                document.getElementById("clienteFormModal").reset();
                document.getElementById("formCheckPromo").checked = true;
            }

            validarCpfInput();
            modal.classList.remove("hidden");
            document.getElementById("formNome").focus();
        }

        function fecharModalCliente() {
            document.getElementById("modalFormCliente").classList.add("hidden");
        }

        function editarCliente(index) {
            if (index >= 0 && index < clientes.length) {
                fecharModalVisualizar();
                abrirModalCliente(clientes[index], index);
            }
        }

        function validarCpfInput() {
            const input = document.getElementById("formCpf");
            const feedback = document.getElementById("formCpfFeedback");
            const icon = document.getElementById("formCpfIcon");

            let valor = input.value.replace(/\\D/g, "").slice(0, 11);

            if (valor.length > 9) {
                input.value = valor.replace(/(\\d{3})(\\d{3})(\\d{3})(\\d{1,2})/, "$1.$2.$3-$4");
            } else if (valor.length > 6) {
                input.value = valor.replace(/(\\d{3})(\\d{3})(\\d{1,3})/, "$1.$2.$3");
            } else if (valor.length > 3) {
                input.value = valor.replace(/(\\d{3})(\\d{1,3})/, "$1.$2");
            } else {
                input.value = valor;
            }

            if (valor.length === 0) {
                feedback.innerText = "Obrigatório (11 dígitos)";
                feedback.className = "text-[10px] font-mono text-content-muted";
                icon.innerHTML = "";
                input.className = "w-full h-10 pl-9 pr-8 rounded-xl bg-surface-input border border-white/10 font-mono text-white placeholder-content-muted text-xs focus:outline-none transition-gourmet";
                return;
            }

            if (valor.length < 11) {
                feedback.innerText = `${11 - valor.length} dígitos restantes`;
                feedback.className = "text-[10px] font-mono text-amber-400";
                icon.innerHTML = "";
                input.className = "w-full h-10 pl-9 pr-8 rounded-xl bg-surface-input border border-amber-500/50 font-mono text-white text-xs focus:outline-none transition-gourmet";
                return;
            }

            const cpfValido = validarCPF(valor);
            if (cpfValido) {
                feedback.innerText = "✓ CPF Válido";
                feedback.className = "text-[10px] font-mono text-emerald-400 font-bold";
                icon.innerHTML = `<svg class="w-4 h-4 text-emerald-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>`;
                input.className = "w-full h-10 pl-9 pr-8 rounded-xl bg-surface-input border border-emerald-500 font-mono text-white text-xs focus:outline-none ring-1 ring-emerald-500/30 transition-gourmet";
            } else {
                feedback.innerText = "✗ CPF Inválido";
                feedback.className = "text-[10px] font-mono text-brand-primary font-bold";
                icon.innerHTML = `<svg class="w-4 h-4 text-brand-primary" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>`;
                input.className = "w-full h-10 pl-9 pr-8 rounded-xl bg-surface-input border border-brand-primary font-mono text-white text-xs focus:outline-none ring-1 ring-brand-primary/30 transition-gourmet";
            }
        }

        // Submissão do Formulário de Cliente
        document.getElementById("clienteFormModal").addEventListener("submit", function(e) {
            e.preventDefault();

            const editIndex = parseInt(document.getElementById("formEditIndex").value, 10);
            const nome = document.getElementById("formNome").value.trim();
            const rawCpf = document.getElementById("formCpf").value.trim();
            const rawTelefone = document.getElementById("formTelefone").value.trim();
            const bairro = document.getElementById("formBairro").value.trim();
            const aceitaPromocoes = document.getElementById("formCheckPromo").checked;

            const cpfValido = validarCPF(rawCpf);
            if (!cpfValido) {
                mostrarToast("CPF Inválido! Verifique os números informados.", "erro");
                document.getElementById("formCpf").focus();
                return;
            }

            const duplicado = clientes.some((c, idx) => {
                if (editIndex >= 0 && idx === editIndex) return false;
                return String(c.cpf || "").replace(/\\D/g, "") === cpfValido;
            });

            if (duplicado) {
                mostrarToast("Já existe um cliente cadastrado com este CPF!", "alerta");
                document.getElementById("formCpf").focus();
                return;
            }

            const dataHora = new Date().toLocaleString("pt-BR");

            if (editIndex >= 0) {
                clientes[editIndex].nome = nome;
                clientes[editIndex].cpf = cpfValido;
                clientes[editIndex].telefone = rawTelefone.replace(/\\D/g, "");
                clientes[editIndex].bairro = bairro;
                clientes[editIndex].aceita_promocoes = aceitaPromocoes;
                salvarClientes();
                mostrarToast(`Cliente ${nome} atualizado com sucesso!`, "sucesso");
            } else {
                clientes.unshift({
                    nome: nome,
                    telefone: rawTelefone.replace(/\\D/g, ""),
                    bairro: bairro,
                    cpf: cpfValido,
                    fonte: "sistema",
                    aceita_promocoes: aceitaPromocoes,
                    cadastrado_em: dataHora
                });
                salvarClientes();
                mostrarToast(`Cliente ${nome} cadastrado com sucesso!`, "sucesso");
            }

            fecharModalCliente();
            renderizarClientes();
        });

        // =========================================================================
        // 7. MODAL VISUALIZAR CLIENTE (COM HISTÓRICO DE PEDIDOS REAL)
        // =========================================================================
        function visualizarCliente(index) {
            if (index < 0 || index >= clientes.length) return;
            const cliente = clientes[index];
            const cpfLimpo = String(cliente.cpf || "").replace(/\\D/g, "");
            const pedidosPorCpf = obterPedidosPorCpf();
            const pedidosCliente = pedidosPorCpf[cpfLimpo] || [];

            const totalGasto = pedidosCliente.reduce((acc, p) => acc + (Number(p.total) || 0), 0);
            const ticketMedio = pedidosCliente.length > 0 ? (totalGasto / pedidosCliente.length) : 0;

            const iniciais = cliente.nome.split(" ").map(p => p[0]).slice(0, 2).join("").toUpperCase();
            document.getElementById("viewAvatar").innerText = iniciais;
            document.getElementById("viewNome").innerText = cliente.nome;
            document.getElementById("viewBairro").innerText = `Região: ${cliente.bairro}`;
            document.getElementById("viewCpf").innerText = formatarCPF(cliente.cpf);
            document.getElementById("viewTelefone").innerText = formatarTelefone(cliente.telefone);
            document.getElementById("viewFonte").innerText = cliente.fonte || "sistema";

            const badgePromo = document.getElementById("viewBadgePromo");
            if (cliente.aceita_promocoes) {
                badgePromo.className = "px-2 py-0.5 rounded-full text-[9px] font-bold bg-semantic-completed text-white";
                badgePromo.innerText = "PROMOÇÕES ATIVAS 🔥";
            } else {
                badgePromo.className = "px-2 py-0.5 rounded-full text-[9px] font-bold bg-white/10 text-content-muted";
                badgePromo.innerText = "SEM PROMOÇÕES";
            }

            // Preenche Histórico de Compras
            document.getElementById("viewTotalPedidosCliente").innerText = pedidosCliente.length;
            document.getElementById("viewGastoTotalCliente").innerText = `R$ ${formatarMoeda(totalGasto)}`;
            document.getElementById("viewTicketMedioCliente").innerText = `R$ ${formatarMoeda(ticketMedio)}`;

            const histContainer = document.getElementById("viewHistoricoPedidosContainer");
            if (pedidosCliente.length === 0) {
                histContainer.innerHTML = `<p class="text-content-muted italic py-1">Nenhum pedido registrado em pedidos.json.</p>`;
            } else {
                histContainer.innerHTML = pedidosCliente.map(p => `
                    <div class="flex items-center justify-between py-1 border-b border-white/5 last:border-0 font-mono">
                        <span class="text-white">Pedido #${p.id} (${p.tipo})</span>
                        <span class="text-emerald-400 font-bold">R$ ${formatarMoeda(p.total)}</span>
                    </div>
                `).join("");
            }

            const cupom = `SAPORE-${cliente.nome.split(" ")[0].toUpperCase()}15`;
            document.getElementById("viewCupomCode").innerText = cupom;

            // Link WhatsApp
            const telLimpo = String(cliente.telefone).replace(/\\D/g, "");
            const msg = encodeURIComponent(`Olá ${cliente.nome}! Tudo bem? Aqui é do Restaurante Sapore Gourmet. Separamos o cupom exclusivo *${cupom}* de 15% para o seu próximo pedido com a gente!`);
            document.getElementById("viewBtnWhatsapp").href = `https://wa.me/55${telLimpo}?text=${msg}`;

            document.getElementById("viewBtnCopiarCupom").onclick = function() {
                navigator.clipboard.writeText(cupom).then(() => {
                    mostrarToast(`Cupom ${cupom} copiado!`, "sucesso");
                }).catch(() => {
                    mostrarToast("Não foi possível copiar.", "alerta");
                });
            };

            document.getElementById("viewBtnEditar").onclick = () => editarCliente(index);
            document.getElementById("modalVisualizarCliente").classList.remove("hidden");
        }

        function fecharModalVisualizar() {
            document.getElementById("modalVisualizarCliente").classList.add("hidden");
        }

        // =========================================================================
        // 8. MODAL EXCLUIR CLIENTE
        // =========================================================================
        function solicitarExclusao(index) {
            if (index < 0 || index >= clientes.length) return;
            clienteIndexParaExcluir = index;
            document.getElementById("modalExcluirNome").innerText = clientes[index].nome;
            document.getElementById("modalExclusao").classList.remove("hidden");
        }

        function fecharModalExclusao() {
            document.getElementById("modalExclusao").classList.add("hidden");
            clienteIndexParaExcluir = null;
        }

        document.getElementById("btnConfirmarExclusao").addEventListener("click", function() {
            if (clienteIndexParaExcluir !== null && clienteIndexParaExcluir >= 0) {
                const removido = clientes.splice(clienteIndexParaExcluir, 1)[0];
                salvarClientes();
                mostrarToast(`Cliente ${removido.nome} excluído!`, "sucesso");
                fecharModalExclusao();
                renderizarClientes();
            }
        });

        // =========================================================================
        // 9. IMPORTAÇÃO & EXPORTAÇÃO JSON
        // =========================================================================
        document.getElementById("exportJsonBtn").addEventListener("click", function() {
            const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(clientes, null, 2));
            const a = document.createElement("a");
            a.setAttribute("href", dataStr);
            a.setAttribute("download", "clientes.json");
            document.body.appendChild(a);
            a.click();
            a.remove();
            mostrarToast("Arquivo clientes.json baixado com sucesso!", "sucesso");
        });

        document.getElementById("importJsonInput").addEventListener("change", function(e) {
            const file = e.target.files[0];
            if (!file) return;

            const reader = new FileReader();
            reader.onload = function(evt) {
                try {
                    const dados = JSON.parse(evt.target.result);
                    if (Array.isArray(dados)) {
                        let importados = 0;
                        dados.forEach(item => {
                            if (item.nome && item.cpf) {
                                const cpfLimpo = validarCPF(item.cpf) || String(item.cpf).replace(/\\D/g, "");
                                clientes.unshift({
                                    nome: item.nome,
                                    telefone: item.telefone || "",
                                    bairro: item.bairro || "Centro",
                                    cpf: cpfLimpo,
                                    fonte: item.fonte || "importado",
                                    aceita_promocoes: item.aceita_promocoes !== false,
                                    cadastrado_em: item.cadastrado_em || new Date().toLocaleString("pt-BR")
                                });
                                importados++;
                            }
                        });
                        salvarClientes();
                        renderizarClientes();
                        mostrarToast(`${importados} clientes importados com sucesso!`, "sucesso");
                    } else {
                        mostrarToast("O arquivo deve conter uma lista JSON.", "erro");
                    }
                } catch (err) {
                    mostrarToast("Erro ao processar o arquivo JSON.", "erro");
                }
            };
            reader.readAsText(file);
            e.target.value = "";
        });

        // =========================================================================
        // 10. TOAST NOTIFICATIONS
        // =========================================================================
        function mostrarToast(mensagem, tipo = "sucesso") {
            const container = document.getElementById("toastContainer");
            const toast = document.createElement("div");

            let border = "border-emerald-500/30";
            let icon = `<svg class="w-4 h-4 text-emerald-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>`;

            if (tipo === "erro") {
                border = "border-brand-primary";
                icon = `<svg class="w-4 h-4 text-brand-primary" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>`;
            } else if (tipo === "alerta") {
                border = "border-amber-500/40";
                icon = `<svg class="w-4 h-4 text-amber-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>`;
            }

            toast.className = `flex items-center gap-2.5 p-3 rounded-full border ${border} bg-surface-card text-white shadow-xl text-xs font-semibold pointer-events-auto transform transition-all duration-300 ease-out translate-y-3 opacity-0`;
            toast.innerHTML = `
                <div class="w-5 h-5 rounded-full bg-white/5 flex items-center justify-center shrink-0">
                    ${icon}
                </div>
                <span class="truncate">${mensagem}</span>
            `;

            container.appendChild(toast);
            setTimeout(() => toast.classList.remove("translate-y-3", "opacity-0"), 20);
            setTimeout(() => {
                toast.classList.add("translate-y-3", "opacity-0");
                setTimeout(() => toast.remove(), 300);
            }, 3200);
        }

        // =========================================================================
        // 11. INICIALIZAÇÃO E EVENT LISTENERS
        // =========================================================================
        document.addEventListener("DOMContentLoaded", function() {
            carregarDados();
            atualizarTelaResumo();

            // Validação de CPF ao digitar
            document.getElementById("formCpf").addEventListener("input", validarCpfInput);

            // Máscara de telefone
            document.getElementById("formTelefone").addEventListener("input", function(e) {
                let v = e.target.value.replace(/\\D/g, "").slice(0, 11);
                if (v.length > 10) {
                    e.target.value = v.replace(/(\\d{2})(\\d{5})(\\d{4})/, "($1) $2-$3");
                } else if (v.length > 6) {
                    e.target.value = v.replace(/(\\d{2})(\\d{4})(\\d{0,4})/, "($1) $2-$3");
                } else if (v.length > 2) {
                    e.target.value = v.replace(/(\\d{2})(\\d{0,5})/, "($1) $2");
                } else {
                    e.target.value = v;
                }
            });

            // Campo de busca em tempo real
            const searchInput = document.getElementById("searchInput");
            const clearSearchBtn = document.getElementById("clearSearchBtn");

            searchInput.addEventListener("input", function() {
                if (this.value) {
                    clearSearchBtn.classList.remove("hidden");
                } else {
                    clearSearchBtn.classList.add("hidden");
                }
                renderizarClientes();
            });

            clearSearchBtn.addEventListener("click", function() {
                searchInput.value = "";
                this.classList.add("hidden");
                renderizarClientes();
                searchInput.focus();
            });

            // Tabs de Tipo de Busca (Todos, Nome, Telefone, CPF)
            document.querySelectorAll(".tipo-busca-tab").forEach(tab => {
                tab.addEventListener("click", function() {
                    document.querySelectorAll(".tipo-busca-tab").forEach(t => {
                        t.className = "tipo-busca-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet";
                    });
                    this.className = "tipo-busca-tab active px-3 py-1 rounded-full font-semibold bg-brand-primary text-white transition-gourmet";
                    tipoBusca = this.getAttribute("data-tipo");
                    renderizarClientes();
                });
            });

            // Tabs de Promoção
            document.querySelectorAll(".filtro-promo-tab").forEach(tab => {
                tab.addEventListener("click", function() {
                    document.querySelectorAll(".filtro-promo-tab").forEach(t => {
                        t.className = "filtro-promo-tab px-3 py-1 rounded-full font-medium text-content-secondary hover:text-white transition-gourmet";
                    });
                    this.className = "filtro-promo-tab active px-3 py-1 rounded-full font-semibold bg-white/10 text-white transition-gourmet";
                    filtroPromo = this.getAttribute("data-promo");
                    renderizarClientes();
                });
            });

            // Filtro por Bairro
            document.getElementById("selectFiltroBairro").addEventListener("change", function(e) {
                filtroBairro = e.target.value;
                renderizarClientes();
            });

            // Ordenação
            document.getElementById("selectOrdenacao").addEventListener("change", function(e) {
                ordemAtual = e.target.value;
                renderizarClientes();
            });

            // Tecla Esc para fechar qualquer modal
            document.addEventListener("keydown", function(e) {
                if (e.key === "Escape") {
                    fecharModalCliente();
                    fecharModalVisualizar();
                    fecharModalExclusao();
                }
            });
        });
    </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"index.html gerado com sucesso! Tamanho: {os.path.getsize('index.html')} bytes")
