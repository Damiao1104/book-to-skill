import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Saude(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/saude":
            self.send_error(404)
            return
        corpo = b'{"status":"ok"}\n'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_request(self, code="-", size="-"):
        print(json.dumps({"evento": "http", "status": code}), flush=True)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Saude).serve_forever()
