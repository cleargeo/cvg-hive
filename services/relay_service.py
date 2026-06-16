#!/usr/bin/env python3
"""
Relay Service - Trinity Node
Ghost Armada Relay Service
"""
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime, timezone

class ServiceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ['/relay/status', '/relay/message', '/relay/broadcast']:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            response = {
                "service": "relay",
                "status": "online",
                "port": 8543,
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
                "service": "relay",
                "available": ['/relay/status', '/relay/message', '/relay/broadcast']
            }
            self.wfile.write(json.dumps(response, indent=2).encode())

    def log_message(self, format, *args):
        pass  # Suppress logging

if __name__ == "__main__":
    port = 8543
    server = HTTPServer(("0.0.0.0", port), ServiceHandler)
    print(f"Relay Service running on port {port}")
    print(f"Endpoints: /relay/status, /relay/message, /relay/broadcast")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
