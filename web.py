import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from app import add


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/add":
            time.sleep(0.6)    # pretend the app got slow
            q = parse_qs(url.query)
            result = add(int(q["a"][0]), int(q["b"][0]))
            body = str(result).encode()
            self.send_response(200)
        else:
            body = b"not found"
            self.send_response(404)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Running on http://localhost:8000")
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()