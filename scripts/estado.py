from http.server import HTTPServer, BaseHTTPRequestHandler
import socket

class Estado(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()

        hostname = socket.gethostname()

        mensaje = f"""
Servidor funcionando

Hostname: {hostname}
Servicio: estado
Estado: ACTIVO
"""
        self.wfile.write(mensaje.encode())

HTTPServer(("0.0.0.0", 8080), Estado).serve_forever()
