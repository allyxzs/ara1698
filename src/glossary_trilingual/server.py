
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo
from .web import PAGE

def handle(method, path, body=b""):
    path = path.split("?")[0]
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps({"ok": True, "agente": "ara1698", "porta": 16980}).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(demo(), ensure_ascii=False).encode()
    if method == "POST" and path == "/api/lookup":
        try:
            return 200, "application/json", json.dumps(analyze(json.loads(body or b"{}")), ensure_ascii=False).encode()
        except Exception as e:
            return 400, "application/json", json.dumps({"error": str(e)}).encode()
    return 404, "application/json", b'{"error":"not found"}'

def serve():
    class H(BaseHTTPRequestHandler):
        def _go(self):
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            code, ct, out = handle(self.command, self.path, body)
            self.send_response(code); self.send_header("Content-Type", ct)
            self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
        do_GET = _go; do_POST = _go
        def log_message(self, *args): pass
    print("ARA 1698 at http://127.0.0.1:16980")
    HTTPServer(("127.0.0.1", 16980), H).serve_forever()
