# Rele Muse <-> Roblox Studio (roda na internet, ex.: Render/Railway gratis)
# Variavel de ambiente SENHA = senha secreta do Guilherme
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
SENHA = os.environ.get("SENHA", "troca-essa-senha")
fila = []
class H(BaseHTTPRequestHandler):
    def _json(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def _ok(self): return self.headers.get("X-Senha") == SENHA
    def do_GET(self):
        if self.path == "/comandos" and self._ok():
            global fila; cmds, fila = fila, []; self._json(cmds)
        elif self.path == "/":
            self._json({"ok": True, "rele": "Muse <-> Roblox Studio"})
        else: self._json({"ok": False}, 403)
    def do_POST(self):
        if self.path == "/enviar" and self._ok():
            n = int(self.headers.get("Content-Length", 0))
            fila.append(json.loads(self.rfile.read(n) or b"{}"))
            self._json({"ok": True, "na_fila": len(fila)})
        else: self._json({"ok": False}, 403)
    def log_message(self, *a): pass
HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8766))), H).serve_forever()
