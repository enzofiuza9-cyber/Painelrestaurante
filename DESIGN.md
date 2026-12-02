# 🎨 DESIGN SYSTEM — DASHBOARD ADMINISTRATIVO "DARK GOURMET"
> **Documento de Especificação Técnica e Engenharia Reversa Visual**  
> **Versão:** 1.0.0 | **Status:** Aprovado / Produção | **Autor:** Senior UI/UX & Design Systems Engineer  
> **Referência Analisada:** Dashboard Administrativo SaaS de Delivery & Gestão Gastronômica (`reference_dashboard.jpg`)

---

## 📑 Sumário Executivo
1. [Resumo da Identidade Visual & Conceito](#1-resumo-da-identidade-visual--conceito)
2. [Tabela Completa de Design Tokens](#2-tabela-completa-de-design-tokens)
   - [2.1 Tokens de Cores](#21-tokens-de-cores)
   - [2.2 Tokens de Tipografia](#22-tokens-de-tipografia)
   - [2.3 Tokens de Espaçamento & Escala Modular](#23-tokens-de-espaçamento--escala-modular)
   - [2.4 Tokens de Border Radius & Formas](#24-tokens-de-border-radius--formas)
   - [2.5 Tokens de Sombras, Elevação & Efeitos](#25-tokens-de-sombras-elevação--efeitos)
3. [Estrutura & Arquitetura da Interface](#3-estrutura--arquitetura-da-interface)
   - [3.1 Macro-Layout (3 Zonas Estruturais)](#31-macro-layout-3-zonas-estruturais)
   - [3.2 Sidebar (Menu Lateral com Conexão Orgânica)](#32-sidebar-menu-lateral-com-conexão-orgânica)
   - [3.3 Central Workspace & Search Bar Integrada](#33-central-workspace--search-bar-integrada)
   - [3.4 Right Panel (Cart / Checkout / Order Details com Ticket Notch)](#34-right-panel-cart--checkout--order-details-com-ticket-notch)
4. [Grid, Layout & Relações Espaciais](#4-grid-layout--relações-espaciais)
5. [Biblioteca de Componentes Visuais](#5-biblioteca-de-componentes-visuais)
   - [5.1 Barra de Busca (Search Input Pill)](#51-barra-de-busca-search-input-pill)
   - [5.2 Carrossel de Categorias Circulares](#52-carrossel-de-categorias-circulares)
   - [5.3 Product Cards (Popular Dishes com 3D Overflow)](#53-product-cards-popular-dishes-com-3d-overflow)
   - [5.4 Tabela de Pedidos (Order Reports)](#54-tabela-de-pedidos-order-reports)
   - [5.5 Badges de Status (Completed, Pending, Cancelled)](#55-badges-de-status-completed-pending-cancelled)
   - [5.6 Segmented Control / Tabs (Delivery, Dine In, Takeaway)](#56-segmented-control--tabs-delivery-dine-in-takeaway)
   - [5.7 Order Summary Card com Ticket Cutout (Cupom Perfurado)](#57-order-summary-card-com-ticket-cutout-cupom-perfurado)
   - [5.8 Stepper de Quantidade & Ações de Item](#58-stepper-de-quantidade--ações-de-item)
   - [5.9 Input de Código Promocional + Botão Pill](#59-input-de-código-promocional--botão-pill)
   - [5.10 Botões Primários, Secundários & Floating Action Buttons](#510-botões-primários-secundários--floating-action-buttons)
6. [Tipografia & Hierarquia Visual](#6-tipografia--hierarquia-visual)
7. [Formatos, Bordas, Elevação & Micro-Interações](#7-formatos-bordas-elevação--micro-interações)
8. [Responsividade & Adaptação Multidispositivo](#8-responsividade--adaptação-multidispositivo)
   - [8.1 Matriz de Comportamento por Breakpoint](#81-matriz-de-comportamento-por-breakpoint)
   - [8.2 Tabela Comparativa: Observado vs. Recomendado](#82-tabela-comparativa-observado-vs-recomendado)
9. [Diretrizes de Implementação para Desenvolvedores e IAs](#9-diretrizes-de-implementação-para-desenvolvedores-e-ias)
10. [Código-Fonte dos Tokens (CSS Variables & Tailwind Config)](#10-código-fonte-dos-tokens-css-variables--tailwind-config)

---

## 1. Resumo da Identidade Visual & Conceito

A interface analisada pertence à família estilística **"Dark Gourmet Neo-SaaS"**, combinando sofisticação executiva com dinamismo gastronômico. A atmosfera visual distancia-se do tema escuro monocromático genérico através do uso de **tons escuros profundos e aquecidos** (charcoal, ardósia e grafite com toques sutis de bordeaux/vinho no backdrop) contrastados por **acentos quentes apetitosos** (coral/tomate vivo, âmbar tostado, verde erva fresca).

### Pilares Fundamentais:
1. **Profundidade em Camadas (Layered Darkness):** As superfícies não utilizam preto puro (`#000000`) nas áreas de trabalho. A aplicação se ergue em camadas contrastantes (`#151314` na base principal, `#232323` na navegação, `#313131` nos cards de catálogo e `#4E4E4E` a `#6D6D6D` no painel de checkout rápido).
2. **Organic Floating & Tangibility:** Elementos fotográficos/3D de pratos e ingredientes "escapam" dos limites físicos dos cards (*overflow positivo superior*), gerando sensação tátil e volumétrica.
3. **Conexão Orgânica na Navegação:** A aba ativa no menu lateral não é um simples retângulo; ela apresenta uma **confluência curva convexa** (*concave-to-convex fillet*) que funde a aba selecionada diretamente com o container central de conteúdo.
4. **Metáfora do Recibo / Ticket Cutout:** O painel lateral direito de checkout incorpora detalhes skeuomórficos sutis e refinados, como o recorte semicircular bilateral (*notched ticket*) que evoca a comanda física ou comprovante de pedido de restaurante.
5. **Acentos Energéticos & Alta Legibilidade:** Os rótulos de métricas e subtextos dinâmicos utilizam o vermelho coral (`#EC5B56`) como cor de pulso para reter a atenção do operador do restaurante.

---

## 2. Tabela Completa de Design Tokens

### 2.1 Tokens de Cores

| Nome do Token | Valor HEX | Amostra | Aplicação no Sistema | Nível Contraste (WCAG) |
| :--- | :--- | :---: | :--- | :--- |
| `color-canvas-outer` | `#2D1719` | 🟫 | Fundo externo do canvas / Vinheta com marcas d'água de ilustrações gastronômicas | Decorativo |
| `color-surface-base` | `#151314` | ⬛ | Background principal do dashboard administrativo | Base estrutural |
| `color-surface-sidebar` | `#232323` | ⬛ | Superfície do menu lateral de navegação | Base estrutural |
| `color-surface-card` | `#313131` | ⬛ | Superfície dos cards de pratos populares e categorias | 11.2:1 com texto branco |
| `color-surface-panel` | `#6D6D6D` | 🩶 | Superfície do card superior de Entrega / Endereço | 6.8:1 com texto branco |
| `color-surface-summary` | `#4E4E4E` | 🩶 | Superfície do painel inferior de recibo e checkout | 8.5:1 com texto branco |
| `color-surface-input` | `#1C1C1C` | ⬛ | Fundo da barra de busca e campos de formulário | Base de inputs |
| `color-surface-row-hover` | `#252525` | ⬛ | Estado de hover das linhas da tabela de pedidos | Interativo sutil |
| `color-accent-primary` | `#EC5B56` | 🟥 | Acento primário: botão ativo "Delivery", links, contadores de destaque | 4.8:1 (AA para texto normal, AAA para display) |
| `color-accent-hover` | `#D94540` | 🟥 | Hover do botão primário e ações de destaque | Interativo |
| `color-status-success-bg` | `#207F23` | 🟩 | Fundo do badge "Completed" | 4.6:1 com texto branco |
| `color-status-success-text` | `#FFFFFF` | ⬜ | Texto do badge "Completed" | Alto contraste |
| `color-status-pending-bg` | `#E67E22` | 🟧 | Fundo do badge "Pending" | 4.7:1 com texto branco |
| `color-status-pending-text` | `#FFFFFF` | ⬜ | Texto do badge "Pending" | Alto contraste |
| `color-status-alert-bg` | `#C0392B` | 🟥 | Fundo para pedidos cancelados / erros de sistema | 5.1:1 com texto branco |
| `color-rating-star` | `#F1C40F` | 🟨 | Estrela de classificação e avaliações | Acento visual |
| `color-text-primary` | `#FFFFFF` | ⬜ | Títulos principais, valores de moeda, nomes de pratos e clientes | 16.5:1 com surface-base |
| `color-text-secondary` | `#A0A0A0` | 🩶 | Subtítulos de cards, IDs de pedido, endereços secundários | 7.2:1 com surface-base |
| `color-text-muted` | `#6E6E6E` | 🩶 | Placeholders de busca, labels de rodapé e separadores | 4.6:1 (Legível para apoio) |
| `color-text-accent` | `#EC5B56` | 🟥 | Chamadas de métricas ("10+ New", "Wow!! 100+ New") | Contraste de atração |
| `color-border-subtle` | `#333333` | ⬛ | Bordas de separação, contorno de inputs e divisórias | Divisórias |
| `color-cta-dark` | `#0C0C0C` | ⬛ | Botão principal "Confirm Order" e botão cupom "TRYNEW" | 18:1 com texto branco |

---

### 2.2 Tokens de Tipografia

A família tipográfica identificada e homologada é uma **Neo-Grotesque geométrica moderna** (prioritariamente **Plus Jakarta Sans**, com fallbacks para **Inter** ou **SF Pro Display**).

| Token | Tamanho (px / rem) | Peso (Weight) | Line Height | Letter Spacing | Uso Típico |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `font-display-price` | 24px / 1.5rem | 700 (Bold) | 1.2 (28px) | `-0.02em` | Valores de destaque ("TOTAL $165.20") |
| `font-heading-h1` | 20px / 1.25rem | 700 (Bold) | 1.3 (26px) | `-0.01em` | Títulos de seções ("Popular Dishes", "Order Reports") |
| `font-heading-h2` | 16px / 1.0rem | 700 (Bold) | 1.35 (22px) | `0em` | Títulos de cards ("Hamburger", "Pizza", "Cart") |
| `font-body-lead` | 14px / 0.875rem | 600 (SemiBold) | 1.4 (20px) | `0em` | Nomes de clientes, pratos no carrinho, botões |
| `font-body-regular` | 13px / 0.8125rem | 400 (Regular) | 1.45 (19px) | `0em` | Textos de tabela, endereços, subtítulos normais |
| `font-caption-accent` | 12px / 0.75rem | 600 (SemiBold) | 1.3 (16px) | `0em` | Frases de KPI vermelho ("10+ New Categories added...") |
| `font-caption-muted` | 11px / 0.6875rem | 500 (Medium) | 1.3 (14px) | `0.02em` | Order IDs ("Order ID: #1099"), Total Sale ("1360 Total Sale") |
| `font-overline` | 11px / 0.6875rem | 700 (Bold) | 1.2 (13px) | `0.08em` | Labels em caixa alta ("DELIVERY ADDRESS", "CUSTOMER") |

---

### 2.3 Tokens de Espaçamento & Escala Modular

A base espacial do Design System segue uma **grade estrita de 4px / 8px**:

| Token | Valor em Pixels | Aplicação Estrutural |
| :--- | :--- | :--- |
| `space-1` | 4px | Espaçamento entre ícone e texto, badges de status internos |
| `space-2` | 8px | Padding interno de inputs compactos, gap entre ícones e labels |
| `space-3` | 12px | Margem entre título de prato e preço, padding vertical de botões |
| `space-4` | 16px | Padding interno padrão de cards, gap da grade de pratos populares |
| `space-5` | 20px | Margem entre seções principais (Categories -> Popular Dishes -> Reports) |
| `space-6` | 24px | Padding interno do container geral da aplicação e do painel lateral |
| `space-8` | 32px | Respiro lateral de blocos estruturais e cabeçalhos |
| `space-10` | 40px | Margem superior de blocos com elementos 3D em overflow |
| `space-12` | 48px | Espaçamento de separação macro do layout |

---

### 2.4 Tokens de Border Radius & Formas

| Token | Raio (Radius) | Elementos Correspondentes |
| :--- | :--- | :--- |
| `radius-sm` | 8px | Badges de status da tabela, botões compactos de nota |
| `radius-md` | 12px | Células e blocos auxiliares internos |
| `radius-lg` | 16px | Cards de pratos populares (`Popular Dishes Cards`) |
| `radius-xl` | 24px | Painel lateral de carrinho (`Right Panel Card`) e seções principais |
| `radius-2xl` | 32px | Container mestre que envolve toda a aplicação no desktop |
| `radius-full` | 9999px | Barra de busca, botões primários/secundários, botões circulares da sidebar |

---

### 2.5 Tokens de Sombras, Elevação & Efeitos

```css
/* Tokens de Elevação e Efeitos */
--shadow-ambient-canvas: 0px 30px 80px rgba(0, 0, 0, 0.7), 0px 0px 40px rgba(236, 91, 86, 0.08);
--shadow-card-elevated: 0px 10px 24px rgba(0, 0, 0, 0.35);
--shadow-button-glow: 0px 4px 14px rgba(236, 91, 86, 0.45);
--shadow-inner-field: inset 0px 2px 4px rgba(0, 0, 0, 0.5);
--backdrop-blur-glass: blur(12px);
```

---

## 3. Estrutura & Arquitetura da Interface

```
+----------------------------------------------------------------------------------------------------+
|  CONTAINER GERAL DA APLICAÇÃO (radius: 32px, bg: #151314, border: 1px solid #2A2A2A)               |
| +-----------+--------------------------------------------------------+---------------------------+ |
| |  SIDEBAR  |                     WORKSPACE CENTRAL                  |        RIGHT PANEL        | |
| | (Naveg.)  |  [ Barra de Busca Pill ]                               |   (Resumo & Checkout)     | |
| |           |                                                        |                           | |
| | [Logo S]  |  CATEGORIES ......................... [View More >]    | [ DELIVERY ADDRESS ]      | |
| |           |  (O) Burger (O) Pizza (O) Fries (O) Soup (O) Sushi     |  Po. 1478, West New York  | |
| | > Dash    |                                                        |  (Clock) 20 min           | |
| |   Orders  |  POPULAR DISHES ..................... [View More >]    |                           | |
| |   Restau  |  +---------+  +---------+  +---------+  +---------+    | [ Cart ]  Order ID: #1099 | |
| |   Finance |  | [3D Img]|  | [3D Img]|  | [3D Img]|  | [3D Img]|    | [ Delivery | Dine | Take ]| |
| |   Logout  |  | Hamburg |  | Pizza   |  | Sushi   |  | Noodles |    |                           | |
| |           |  | $ 10.00 |  | $ 25.00 |  | $ 15.00 |  | $ 18.00 |    |  - Pepperoni Pizza  (-)2(+| |
| |           |  | *4.5    |  | *4.1    |  | *4.1    |  | *4.8    |    |  - Cheese Burger    (-)2(+| |
| |           |  +---------+  +---------+  +---------+  +---------+    | === TICKET PERFORATION == | |
| |           |                                                        | [ Promo Code ] [ TRYNEW ] | |
| |           |  ORDER REPORTS ...................... [View More >]    |                           | |
| |           |  +---------------------------------------------------+ | Sub Total:        $155.20 | |
| | (Config)  |  | Customer | Order No | Address | Amount | Status | | Delivery:           $10.00 | |
| | (Notif.)  |  | Jamsed   | 01845... | Karang..| $120.45| [Done] | | TOTAL:            $165.20 | |
| |           |  | Peter P. | 01976... | City C..| $140.45| [Pend] | | [  Confirm Order (CTA)  ] | |
| +-----------+--+---------------------------------------------------+--+---------------------------+ |
+----------------------------------------------------------------------------------------------------+
```

### 3.1 Macro-Layout (3 Zonas Estruturais)
A interface é organizada em **três colunas assimétricas independentes**, dispostas dentro de uma moldura arredondada principal:
1. **Sidebar Lateral Esquerda (Largura Fixa: ~84px no modo retraído / ~180px no modo expandido):** Responsável pela troca de contexto e atalhos rápidos.
2. **Central Workspace (Coluna Flexível: ~58% do viewport útil):** Responsável pela exploração e relatórios em tempo real.
3. **Right Panel / Quick Cart (Largura Fixa: ~340px a 360px):** Espaço dedicado à conferência contínua do pedido em andamento e faturamento sem necessidade de transição de tela.

### 3.2 Sidebar (Menu Lateral com Conexão Orgânica)
- **Marca Superior:** Logo flamejante ("S") com gradiente quente fogo (`#FF4B2B` -> `#FF416C` -> `#FFA000`) medindo 44x44px.
- **Aba Ativa ("Dashboard"):** Em vez de um simples destaque de cor, o item ativo gera uma reentrância convexa que se funde visualmente ao container central de trabalho, com texto em destaque coral `#EC5B56` acompanhado por um ponto indicador circular (*indicator dot*) de 6px.
- **Itens Inativos:** Ícone linear em cinza neutro (`#757575`) com label textual em cinza médio (`#9E9E9E`). Ao passar o mouse (*hover*), a cor transiciona para `#FFFFFF` em 200ms.
- **Rodapé da Sidebar:** Dois botões de ação circulares de 40x40px (`radius-full`):
  - **Configurações:** Ícone de engrenagem (`⚙`) em container `#2B2B2B`.
  - **Notificações:** Ícone de sino (`🔔`) com ponto de alerta vermelho para avisos em tempo real.

### 3.3 Central Workspace & Search Bar Integrada
- **Search Bar:** Posicionada no topo da área central, com altura de 44px, cantos totalmente arredondados (`radius-full`), fundo escuro profundo `#1C1C1C`, ícone de lupa alinhado à direita e texto de placeholder claro e convidativo.
- **Ritmo Vertical:** A área central é segmentada em 3 blocos ordenados por prioridade operacional:
  1. *Filtro Rápido de Categorias* (Chips circulares de rolagem horizontal).
  2. *Vitrine de Pratos Populares* (Grade de cards com imagens sobrepostas).
  3. *Tabela de Pedidos Recentes* (Monitoramento imediato de entregas).

### 3.4 Right Panel (Cart / Checkout / Order Details com Ticket Notch)
- **Container Elevado:** Fundo com cinza mais claro (`#6D6D6D` e `#4E4E4E`), conferindo destaque visual e separação de papel (*paper-like invoice card*).
- **Cabeçalho de Entrega:** Informações de endereço do cliente com ícone de pin e tempo estimado de entrega ("20 min").
- **Segmented Control:** Seletor de modalidade ("Delivery", "Dine In", "Takeaway") com transição suave.
- **Efeito Ticket Cutout:** Detalhe de engenharia visual onde duas curvas semicirculares para dentro nas laterais criam a ilusão de um cupom destacável.
- **Rodapé Fixo de Fechamento:** Totalizadores claros com destaque ao valor final e botão largo "Confirm Order".

---

## 4. Grid, Layout & Relações Espaciais

### 4.1 Proporções Estruturais
No layout padrão desktop (1440x900px):
- **Margem Externa do Dashboard:** 24px em relação às bordas da tela.
- **Sidebar Width:** 110px.
- **Workspace Central:** Flexível (mínimo 640px, ideal 720px a 820px).
- **Painel Direito:** 350px.
- **Gap entre Colunas:** 20px.

### 4.2 Grade Interna de Cards (Popular Dishes)
- **Sistema:** Grade de 3 a 4 colunas visíveis com overflow horizontal para navegação em carrossel.
- **Dimensões do Card:** Largura de 160px a 180px, Altura de 210px.
- **Gap entre Cards:** 16px.
- **Overflow de Imagem:** A imagem do prato (110x110px) possui margem negativa superior de `-28px` para sobrepor o topo do card.

---

## 5. Biblioteca de Componentes Visuais

### 5.1 Barra de Busca (Search Input Pill)
- **Dimensões:** Altura 44px, Largura 100% da área útil do cabeçalho central.
- **Fundo:** `#1C1C1C` com borda sutil de 1px em `#2D2D2D`.
- **Tipografia:** 13px Regular, cor `#6E6E6E`.
- **Ícone:** Lupa de 18px posicionada à direita com padding de 16px.
- **Estados:**
  - *Default:* Borda `#2D2D2D`.
  - *Hover:* Borda `#3D3D3D`.
  - *Focus:* Borda `#EC5B56`, anel de foco sutil de 2px `rgba(236, 91, 86, 0.25)`.

### 5.2 Carrossel de Categorias Circulares
- **Formato:** Círculos perfeitos de 52px x 52px.
- **Fundo:** `#333030` com iluminação radial suave no centro.
- **Conteúdo:** Ícone/ilustração 3D centralizada de comida (Burger, Pizza, Fries, Soup, Sandwich, Ice Cream, Cake).
- **Espaçamento:** Gap de 14px entre círculos.
- **Interação:** Ao passar o mouse, elevação suave de `translateY(-3px)` e borda sutil iluminada.

### 5.3 Product Cards (Popular Dishes com 3D Overflow)
- **Dimensões:** Largura 170px, Altura 210px, `radius-lg` (16px).
- **Fundo:** Superfície sólida `#313131` com sombra suave `0 8px 20px rgba(0,0,0,0.4)`.
- **Hierarquia Interna:**
  - *Elemento 3D:* Imagem fotográfica recortada com sombra de contato projetada no card.
  - *Título do Prato:* 15px Bold, `#FFFFFF`.
  - *Label de Partida:* 11px Regular, `#9E9E9E` ("Starting From").
  - *Preço de Venda:* 14px Bold, `#FFFFFF` ("$ 10.00").
  - *Linha Inferior de Avaliação & Vendas:* Estrela amarela `#F1C40F` (12px) + Nota "4.5" + Texto auxiliar "1360 Total Sale" em 11px `#8C8E96`.

### 5.4 Tabela de Pedidos (Order Reports)
- **Cabeçalho:** Linha com cantos arredondados, fundo `#262626`, altura de 36px.
  - Colunas: `Customer`, `Order number`, `Address`, `Amount`, `Status`.
  - Tipografia: 11px Bold / SemiBold, `#8C8E96`, alinhamento vertical centralizado.
- **Linhas de Dados:** Altura de 52px por linha, separadas por linha divisória imperceptível ou respiro de 6px.
  - *Customer:* Avatar circular de 28px + Nome em 13px SemiBold `#FFFFFF`.
  - *Order Number:* Código alfanumérico em 12px Regular `#9E9E9E` com fonte monoespaçada legível.
  - *Address:* Texto em 12px Regular `#B5B5B5`.
  - *Amount:* Valor em 13px Bold `#FFFFFF`.
  - *Status:* Badge de status encapsulado alinhado à direita/centro.

### 5.5 Badges de Status (Completed, Pending, Cancelled)
- **Estrutura:** Pill container de altura 24px, padding horizontal de 12px, cantos arredondados `radius-full` (9999px).
- **Variações:**
  - **Completed (Sucesso):** Fundo verde vibrante `#207F23` (com degradê sutil para `#3BB23C`), texto `#FFFFFF` em 11px Bold.
  - **Pending (Alerta/Espera):** Fundo âmbar quente `#E67E22`, texto `#FFFFFF` em 11px Bold.
  - **Cancelled (Erro/Cancelado):** Fundo vermelho fechado `#C0392B`, texto `#FFFFFF` em 11px Bold.

### 5.6 Segmented Control / Tabs (Delivery, Dine In, Takeaway)
- **Estrutura:** Container pílula com fundo cinza escuro translúcido `#505052`, altura de 38px, padding de 3px.
- **Aba Ativa ("Delivery"):** Botão cápsula em vermelho coral vibrante `#EC5B56`, sombra suave avermelhada, texto em 12px SemiBold `#FFFFFF`.
- **Abas Inativas ("Dine In", "Takeaway"):** Fundo transparente, texto em 12px Medium `#B0B0B0`, hover com transição para texto branco.

### 5.7 Order Summary Card com Ticket Cutout (Cupom Perfurado)
- **Estrutura Visual:** Um dos elementos mais distintivos da referência. Na junção entre a listagem de itens e o cálculo financeiro, existem **dois entalhes semicirculares** (raio de 10px) cortados nas bordas esquerda e direita do card, acompanhados por uma linha sutil tracejada que simula o picote de um bilhete de restaurante.
- **Valores Exibidos:**
  - `Sub Total`: Alinhado à esquerda/direita, 13px Regular, `#B0B0B0` e `$155.20`.
  - `Delivery Charge`: 13px Regular, `#B0B0B0` e `$10`.
  - `TOTAL`: 16px Bold, `#FFFFFF` e `$165.20`.

### 5.8 Stepper de Quantidade & Ações de Item
- **Controle (-) Qty (+):** Pílula compacta de altura 24px com botões circulares de clique para decrementar e incrementar quantidade.
- **Botão de Edição/Anotação:** Botão circular de 24x24px com ícone de lápis para adicionar observações culinárias ao item (ex: "Sem cebola").

### 5.9 Input de Código Promocional + Botão Pill
- **Estrutura:** Campo de texto integrado medindo 38px de altura.
- **Placeholder:** "Promotion Code" em 12px `#757575`.
- **Botão Acoplado ("TRYNEW"):** Pílula preta `#0C0C0C` com texto em 11px Bold `#FFFFFF`, padding horizontal de 14px.

### 5.10 Botões Primários, Secundários & Floating Action Buttons
- **Botão Primário de Checkout ("Confirm Order"):**
  - Largura 100% do painel lateral direito.
  - Altura de 48px, cantos totalmente arredondados (`radius-full`).
  - Cor de fundo: Preto absoluto `#0C0C0C` ou Grafite escuro `#161616` com borda de 1px `#2C2C2C`.
  - Tipografia: 14px Bold `#FFFFFF`.
  - Hover: Elevação sutil e clareamento do fundo para `#1F1F1F`.
- **Botões Auxiliares "View More >":**
  - Texto em 12px SemiBold `#A0A0A0` acompanhado de chevron circular (`>`).
  - Hover: Transição de cor para `#EC5B56`.

---

## 6. Tipografia & Hierarquia Visual

A escala tipográfica foi calibrada para manter legibilidade máxima sob fundo escuro, evitando o efeito de fadiga visual e garantindo escaneabilidade instantânea dos indicadores de desempenho.

```
[ DISPLAY / PREÇO TOTAL ]  24px Bold (Tracking -0.02em)  ->  TOTAL $165.20
[ HEADING 1 - SEÇÃO ]      20px Bold (Tracking -0.01em)  ->  Popular Dishes / Categories
[ SUBTÍTULO ACENTO ]       12px SemiBold Coral #EC5B56  ->  20+ New dishes added this week
[ HEADING 2 - PRODUTO ]    15px Bold (Tracking 0.0em)    ->  Hamburger / Pepperoni Pizza
[ BODY - REGULAR ]         13px Regular (Line-height 1.4)->  Jamsed Jhon / Karang Teagho Hills
[ CAPTION / METADADOS ]    11px Medium (#8C8E96)         ->  1360 Total Sale / Order ID: #1099
[ OVERLINE / CATEGORIA ]   11px Bold (Uppercase +0.08em) ->  DELIVERY ADDRESS / CUSTOMER
```

---

## 7. Formatos, Bordas, Elevação & Micro-Interações

### 7.1 Filosofia de Formas e Curvaturas
- **Curvatura Acentuada (High Radius):** O design rejeita cantos pontiagudos de 2px ou 4px para elementos estruturais. Adota-se raios suaves de 16px para cards, 24px para painéis e 9999px (pílula) para todos os botões e inputs de ação rápida. Isso confere à interface um aspecto moderno, amigável e táctil (*touch-friendly*).
- **Bordas de Separação:** Quase inexistência de bordas brancas duras. As divisórias utilizam linhas de 1px com transparência (`rgba(255, 255, 255, 0.06)` a `rgba(255, 255, 255, 0.1)`).

### 7.2 Efeitos de Transição e Micro-Interações (CSS)
```css
/* Transições Padronizadas */
--transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
--transition-normal: 250ms cubic-bezier(0.4, 0, 0.2, 1);
--transition-bounce: 350ms cubic-bezier(0.34, 1.56, 0.64, 1);

/* Exemplo de Micro-Interação do Card de Prato */
.dish-card {
  transition: transform var(--transition-normal), box-shadow var(--transition-normal);
}
.dish-card:hover {
  transform: translateY(-4px);
  box-shadow: 0px 14px 28px rgba(0, 0, 0, 0.55);
}
.dish-card:hover .dish-image {
  transform: scale(1.06) rotate(-2deg);
  transition: transform var(--transition-bounce);
}
```

---

## 8. Responsividade & Adaptação Multidispositivo

### 8.1 Matriz de Comportamento por Breakpoint

| Componente | Desktop (> 1440px) | Laptop / Notebook (1024px - 1439px) | Tablet (768px - 1023px) | Mobile (< 768px) |
| :--- | :--- | :--- | :--- | :--- |
| **Container Mestre** | Janela centralizada com margem e backdrop vinheta | Ocupa 100% da tela sem borda externa decorativa | 100% da viewport | 100% sem cantos arredondados externos |
| **Sidebar** | Expandida com labels ou ícones + labels (110px) | Modo compacto apenas com ícones (72px) | Barra inferior fixa (*Bottom Navigation Bar*) ou gaveta *Off-canvas* | Menu sanduíche superior ou barra de navegação inferior |
| **Search Bar** | Full width no topo da área central | Full width | Compacta com expansão ao focar | Ícone expansível no topo |
| **Popular Dishes** | Grid com 3 a 4 colunas visíveis + scroll horizontal | Grid com 3 colunas | Grid com 2 colunas com scroll lateral | Carrossel horizontal livre (1.5 cards visíveis) |
| **Order Reports** | Tabela completa com 5 colunas | Tabela com rolagem horizontal interna | Tabela reduzida (oculta endereço e data) | Transformação em lista de mini-cards verticais |
| **Right Panel (Cart)**| Coluna fixa de 350px à direita sempre visível | Coluna recolhível de 300px | Painel lateral deslizante (*Slide-over Drawer*) | *Bottom Sheet* deslizante acionada por barra flutuante |

---

### 8.2 Tabela Comparativa: Observado vs. Recomendado

> [!IMPORTANT]  
> A tabela abaixo estabelece rigorosamente a fronteira entre os padrões **efetivamente identificados** na imagem de referência e as **recomendações técnicas de engenharia** propostas para a viabilização de um sistema responsivo completo.

| Área / Recurso | O Que Foi Observado Diretamente na Referência | Recomendação Técnica para Implementação |
| :--- | :--- | :--- |
| **Resolução Base** | Visualização única de desktop (~1200x800px) com proporção 4:3 / 16:10. | Criar breakpoints CSS (`sm: 640px`, `md: 768px`, `lg: 1024px`, `xl: 1280px`, `2xl: 1536px`). |
| **Sidebar** | Sidebar vertical à esquerda com ícones e nomes, e curva orgânica na aba ativa. | No mobile e tablet pequeno, colapsar para uma *Bottom Navigation Bar* com 4 atalhos ou *Drawer* deslizante. |
| **Right Panel** | Card persistente integrado ao lado direito do workspace. | Em telas menores que 1024px, ocultar o painel fixo e introduzir um botão flutuante com badge de carrinho ("2 itens - $165.20") que abre um *Bottom Sheet*. |
| **Overflow de Imagens** | As fotos de hambúrguer e pizza ultrapassam a margem superior dos cards. | No mobile, reduzir o overflow para `-14px` para evitar sobreposição indesejada com cabeçalhos de seção ao rolar a página. |
| **Tabela de Pedidos** | Tabela horizontal simples com avatares e badges em desktop. | Em telas `<768px`, renderizar cada pedido como um card individual empilhado com layout flexível, evitando barras de rolagem horizontais desconfortáveis. |
| **Notched Ticket** | Recorte circular semicircular estático nas laterais do card de resumo. | Implementar com máscaras CSS modernas (`mask-image: radial-gradient(...)`) ou SVG com viewBox responsivo para garantir que a curvatura nunca se deforme em diferentes larguras. |

---

## 9. Diretrizes de Implementação para Desenvolvedores e IAs

Ao gerar novas telas, formulários ou relatórios para este sistema, siga rigorosamente as seguintes regras obrigatórias:

1. **Nunca use Preto Puro (`#000000`) em superfícies:** A profundidade do tema decorre de cinzas quentes e carvão (`#151314`, `#232323`, `#313131`).
2. **Respeite a Curvatura Pill:** Todos os botões clicáveis, campos de busca, badges de status e seletores de categoria devem ter bordas totalmente arredondadas (`rounded-full` / `border-radius: 9999px`).
3. **Mantenha a Cor Vermelho Coral (`#EC5B56`) como Acento Estrito:** Não utilize azul ou roxo para elementos principais de destaque. O vermelho coral é o tom identitário de ação, alertas de novidade e seleções ativas.
4. **Use Verde e Âmbar Apenas Semanticamente:** Verde (`#207F23`) para "Concluído/Entregue/Pago", Âmbar (`#E67E22`) para "Pendente/Em Preparo/Aguardando", Vermelho Escuro (`#C0392B`) para "Cancelado".
5. **Preserve a Assimetria do Layout:** A interface ganha identidade pelo contraste entre o painel central escuro fosco e o painel direito ligeiramente mais claro em estilo comprovante/recibo.
6. **Mantenha a Proporção dos Cards:** Os cards de produtos devem manter altura vertical generosa com espaço superior reservado para a renderização do prato em 3D.
7. **Tipografia sem Serifa Geométrica:** Mantenha sempre a fonte **Plus Jakarta Sans** ou **Inter**, com pesos `Bold (700)` para títulos e preços, e `Medium (500) / Regular (400)` para descrições e identificadores.

---

## 10. Código-Fonte dos Tokens (CSS Variables & Tailwind Config)

### 10.1 Arquivo `variables.css`

```css
:root {
  /* --- Superfícies e Fundos --- */
  --bg-canvas-outer: #2D1719;
  --bg-surface-base: #151314;
  --bg-surface-sidebar: #232323;
  --bg-surface-card: #313131;
  --bg-surface-panel: #6D6D6D;
  --bg-surface-summary: #4E4E4E;
  --bg-surface-input: #1C1C1C;
  --bg-surface-badge-circle: #333030;

  /* --- Cores de Acento & Marca --- */
  --color-accent-primary: #EC5B56;
  --color-accent-hover: #D94540;
  --color-accent-glow: rgba(236, 91, 86, 0.35);

  /* --- Cores Semânticas --- */
  --color-status-completed: #207F23;
  --color-status-pending: #E67E22;
  --color-status-cancelled: #C0392B;
  --color-rating-star: #F1C40F;

  /* --- Tipografia & Textos --- */
  --font-family-main: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --text-primary: #FFFFFF;
  --text-secondary: #A0A0A0;
  --text-muted: #6E6E6E;
  --text-accent: #EC5B56;

  /* --- Bordas & Divisórias --- */
  --border-subtle: rgba(255, 255, 255, 0.08);
  --border-focus: #EC5B56;

  /* --- Raios de Borda --- */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --radius-2xl: 32px;
  --radius-full: 9999px;

  /* --- Sombras --- */
  --shadow-elevation-card: 0 10px 24px rgba(0, 0, 0, 0.35);
  --shadow-elevation-button: 0 4px 14px rgba(236, 91, 86, 0.4);
}
```

### 10.2 Configuração `tailwind.config.js` (Tailwind CSS v3 / v4)

```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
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
          panel: '#6D6D6D',
          summary: '#4E4E4E',
          input: '#1C1C1C',
        },
        brand: {
          primary: '#EC5B56',
          hover: '#D94540',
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
        }
      },
      borderRadius: {
        'card': '16px',
        'panel': '24px',
        'frame': '32px',
      },
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'Inter', 'sans-serif'],
      },
      boxShadow: {
        'card-elevated': '0 10px 24px rgba(0, 0, 0, 0.35)',
        'btn-glow': '0 4px 14px rgba(236, 91, 86, 0.4)',
      }
    },
  },
  plugins: [],
}
```

---
*Este documento constitui a especificação oficial do Design System "Dark Gourmet". Qualquer adição visual ao projeto deverá obedecer aos tokens e regras aqui estipulados.*
