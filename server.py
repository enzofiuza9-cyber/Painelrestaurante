# -*- coding: utf-8 -*-
"""
Servidor Local de Sincronização em Tempo Real — Sapore Gourmet
Conecta a interface web (index.html) diretamente ao arquivo clientes.json no disco.
Nenhuma biblioteca externa necessária (utiliza apenas a biblioteca padrão do Python).
"""

import http.server
import socketserver
import json
import os
import urllib.parse
import webbrowser

from analise import ranking_clientes, resumo_vendas
from graficos import GRAFICOS_DISPONIVEIS

PORT = 8000
ARQUIVO_CLIENTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clientes.json")
ARQUIVO_PEDIDOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pedidos.json")

def carregar_clientes():
    if os.path.exists(ARQUIVO_CLIENTES):
        try:
            with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[ERRO] Falha ao ler clientes.json: {e}")
            return []
    return []

def salvar_clientes(lista):
    try:
        with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
            json.dump(lista, f, ensure_ascii=False, indent=2)
        print(f"[INFO] clientes.json atualizado com sucesso no disco! ({len(lista)} clientes)")
        return True
    except Exception as e:
        print(f"[ERRO] Falha ao salvar clientes.json: {e}")
        return False

def carregar_pedidos():
    if os.path.exists(ARQUIVO_PEDIDOS):
        try:
            with open(ARQUIVO_PEDIDOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

class GourmetRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Habilitar CORS para permitir requisições de file:/// ou outros hosts
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def _enviar_json(self, status_code, payload):
        """Envia uma resposta JSON com encoding UTF-8."""
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/status":
            clientes = carregar_clientes()
            resp = {
                "status": "online",
                "arquivo": ARQUIVO_CLIENTES,
                "total_clientes": len(clientes),
                "total_pedidos": len(carregar_pedidos())
            }
            self._enviar_json(200, resp)
            return

        elif path == "/api/clientes":
            self._enviar_json(200, carregar_clientes())
            return

        elif path == "/api/pedidos":
            self._enviar_json(200, carregar_pedidos())
            return

        elif path == "/api/vendas/resumo":
            self._enviar_json(200, resumo_vendas())
            return

        elif path == "/api/vendas/ranking":
            query = urllib.parse.parse_qs(parsed.query)
            try:
                limite = max(1, min(100, int(query.get("limite", ["10"])[0])))
            except (TypeError, ValueError):
                limite = 10
            self._enviar_json(200, ranking_clientes(limite=limite))
            return

        elif path.startswith("/api/graficos/"):
            nome = path[len("/api/graficos/"):].strip("/")
            func = GRAFICOS_DISPONIVEIS.get(nome)
            if not func:
                self._enviar_json(
                    404,
                    {
                        "erro": f"Gráfico '{nome}' não encontrado.",
                        "disponiveis": list(GRAFICOS_DISPONIVEIS.keys()),
                    },
                )
                return
            self._enviar_json(200, func())
            return

        elif path.startswith("/api/"):
            self._enviar_json(404, {"erro": f"Rota '{path}' não encontrada."})
            return

        # Para qualquer outro arquivo estático (index.html, app.js, imagens, etc.)
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length)

        try:
            payload = json.loads(post_data.decode("utf-8"))
        except Exception:
            payload = None

        if path == "/api/sincronizar" or path == "/api/salvar-todos":
            if isinstance(payload, list):
                sucesso = salvar_clientes(payload)
                self.send_response(200 if sucesso else 500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                resp = {"sucesso": sucesso, "total": len(payload), "mensagem": "Arquivo clientes.json salvo com sucesso no disco!"}
                self.wfile.write(json.dumps(resp, ensure_ascii=False).encode("utf-8"))
                return
            else:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b'{"erro": "Payload deve ser uma lista de clientes"}')
                return

        elif path == "/api/clientes":
            # Adicionar novo cliente
            if isinstance(payload, dict):
                clientes = carregar_clientes()
                # Verifica se CPF já existe
                cpf_novo = payload.get("cpf", "").strip()
                cpf_numeros = "".join(filter(str.isdigit, cpf_novo))
                
                # Se já existir, atualiza; senão, adiciona no topo
                encontrado = False
                for i, c in enumerate(clientes):
                    c_cpf_nums = "".join(filter(str.isdigit, c.get("cpf", "")))
                    if c_cpf_nums and c_cpf_nums == cpf_numeros:
                        clientes[i] = payload
                        encontrado = True
                        break
                if not encontrado:
                    clientes.insert(0, payload)

                sucesso = salvar_clientes(clientes)
                self.send_response(200 if sucesso else 500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                resp = {"sucesso": sucesso, "total": len(clientes), "mensagem": "Cliente gravado em clientes.json com sucesso!"}
                self.wfile.write(json.dumps(resp, ensure_ascii=False).encode("utf-8"))
                return

        self.send_response(404)
        self.end_headers()

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/clientes":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
            except Exception:
                payload = None

            if isinstance(payload, dict):
                clientes = carregar_clientes()
                cpf_alvo = "".join(filter(str.isdigit, payload.get("cpf", "")))
                atualizado = False
                for i, c in enumerate(clientes):
                    if "".join(filter(str.isdigit, c.get("cpf", ""))) == cpf_alvo:
                        clientes[i] = payload
                        atualizado = True
                        break
                if not atualizado and "index" in payload:
                    idx = int(payload["index"])
                    if 0 <= idx < len(clientes):
                        clientes[idx] = payload["cliente"]
                        atualizado = True

                if atualizado:
                    salvar_clientes(clientes)
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(json.dumps({"sucesso": True, "total": len(clientes)}).encode("utf-8"))
                    return

            self.send_response(400)
            self.end_headers()
            return

        self.send_response(404)
        self.end_headers()

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed.query)
        cpf = query.get("cpf", [""])[0]
        cpf_nums = "".join(filter(str.isdigit, cpf))

        if cpf_nums:
            clientes = carregar_clientes()
            clientes_filtrados = [c for c in clientes if "".join(filter(str.isdigit, c.get("cpf", ""))) != cpf_nums]
            if len(clientes_filtrados) < len(clientes):
                salvar_clientes(clientes_filtrados)
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"sucesso": True, "removidos": len(clientes) - len(clientes_filtrados)}).encode("utf-8"))
                return

        self.send_response(400)
        self.end_headers()

def iniciar_servidor():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), GourmetRequestHandler) as httpd:
        print("=" * 70)
        print("🚀 SERVIDOR SAPORE GOURMET INICIADO COM SUCESSO!")
        print(f"👉 Acesse a aplicação em: http://localhost:{PORT}")
        print(f"💾 Arquivo vinculado: {ARQUIVO_CLIENTES}")
        print("⚡ Qualquer alteração (cadastrar, editar, excluir) será gravada")
        print("   DIRETAMENTE no arquivo clientes.json do seu computador em tempo real!")
        print("=" * 70)
        print("Pressione Ctrl+C para encerrar o servidor quando desejar.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")

if __name__ == "__main__":
    iniciar_servidor()
