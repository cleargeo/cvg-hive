#!/usr/bin/env python3
"""
Health Service - Trinity Node
Ghost Armada Health Service
"""
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime, timezone

class ServiceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ['/health', '/health/status', '/health/nodes']:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            response = {
                "service": "health",
                "status": "online",
                "port": 8547,
                "armada": "THE GHOST ARMADA",
                "endpoint": self.path,
                "timestamp": datetime.now(timezone.utc).isoformat()
            }
            self.wfile.write(json.dumps(response, indent=2).encode())
        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            response = {
                "error": "not found",
                "service": "health",
                "available": ['/health', '/health/status', '/health/nodes']
            }
            self.wfile.write(json.dumps(response, indent=2).encode())

    def log_message(self, format, *args):
        pass  # Suppress logging

if __name__ == "__main__":
    port = 8547
    server = HTTPServer(("0.0.0.0", port), ServiceHandler)
    print(f"Health Service running on port {port}")
    print(f"Endpoints: /health, /health/status, /health/nodes")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
