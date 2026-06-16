#!/usr/bin/env python3
"""
Api Service - Trinity Node
Ghost Armada Api Service
"""
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime, timezone

class ServiceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ['/api/status', '/api/armada', '/api/agents']:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            response = {
                "service": "api",
                "status": "online",
                "port": 8544,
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
                "service": "api",
                "available": ['/api/status', '/api/armada', '/api/agents']
            }
            self.wfile.write(json.dumps(response, indent=2).encode())

    def log_message(self, format, *args):
        pass  # Suppress logging

if __name__ == "__main__":
    port = 8544
    server = HTTPServer(("0.0.0.0", port), ServiceHandler)
    print(f"Api Service running on port {port}")
    print(f"Endpoints: /api/status, /api/armada, /api/agents")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
