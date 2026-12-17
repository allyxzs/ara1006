"""Local-only HTTP server on 127.0.0.1:10060."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import AGENT, PORT, demo, guide
from .web import page_html


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(200, page_html(), "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": AGENT, "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo(), ensure_ascii=False))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/guide":
            self._send(404, json.dumps({"error": "not found"}))
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(guide(data), ensure_ascii=False))
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, json.dumps({"error": str(exc)}))

    def log_message(self, *args):
        pass


def serve(port=PORT):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ara1006 Forest Guide at http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
