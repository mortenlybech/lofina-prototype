# Lokal preview-server til prototypen, der slår browser-cache fra,
# så man altid ser den nyeste version af siderne, når man klikker rundt.
import http.server, socketserver, sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8411

class NoCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), NoCache) as httpd:
    print(f"Serving on http://localhost:{PORT}")
    httpd.serve_forever()
