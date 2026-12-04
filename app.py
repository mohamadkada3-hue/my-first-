from http.server import HTTPServer, BaseHTTPRequestHandler


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("<h1>Hello Version 2! My App is Live on the Cloud!</h1>".encode("utf-8"))

server = HTTPServer(("0.0.0.0", 8080), SimpleHandler)
print("Server running on port 8080...")
server.serve_forever()
