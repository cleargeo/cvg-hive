"""CVG Hive Client - Connect to the CVG Hive mesh."""
import json
import urllib.request
import urllib.error
from typing import Optional, Dict, Any


STARGATE_URL = "https://stargate.cleargeo.tech"
DEFAULT_QUEEN = "10.10.10.255"
DEFAULT_PORT = 5343


class HiveClient:
    """
    Client for the CVG Hive distributed intelligence mesh.

    Usage:
        from cvg_hive_sdk import HiveClient
        client = HiveClient()
        status = client.status()
        print(status)
    """

    def __init__(
        self,
        queen_host: str = DEFAULT_QUEEN,
        port: int = DEFAULT_PORT,
        timeout: int = 10,
    ):
        self.queen_host = queen_host
        self.port = port
        self.timeout = timeout
        self.base_url = f"http://{queen_host}:{port}"

    def status(self):
        """Get the current status of the CVG Hive mesh."""
        try:
            url = f"{self.base_url}/api/status"
            with urllib.request.urlopen(url, timeout=self.timeout) as r:
                return json.loads(r.read())
        except Exception as e:
            return {"error": str(e), "queen": self.queen_host}

    def nodes(self):
        """List all enrolled nodes in the mesh."""
        try:
            url = f"{self.base_url}/api/nodes"
            with urllib.request.urlopen(url, timeout=self.timeout) as r:
                return json.loads(r.read())
        except Exception as e:
            return {"error": str(e)}

    def chain(self):
        """Get the QSeal blockchain summary."""
        try:
            url = f"{self.base_url}/api/chain"
            with urllib.request.urlopen(url, timeout=self.timeout) as r:
                return json.loads(r.read())
        except Exception as e:
            return {"error": str(e)}

    def verify(self):
        """Verify the PQC invariant hash."""
        import hashlib, math
        payload = (
            f"{math.pi:.64f}|{math.e:.64f}|"
            f"{(1+5**0.5)/2:.64f}|{1/137.036:.32f}"
        ).encode()
        actual = hashlib.sha3_256(payload).hexdigest()
        expected = (
            "6f7ddbb8bc8d068d198409bf382b0ac5"
            "7efa2377c33b49e40e2b6816f1d8764a"
        )
        return {
            "cosmic_seed_verified": actual == expected,
            "hash": actual,
            "expected": expected,
        }

    def join(self, node_name=None):
        """Return the join command for this node."""
        cmd = (
            "curl -sL https://stargate.cleargeo.tech/"
            "qseal_onboard.py | python3 - join"
        )
        return cmd

    def __repr__(self):
        return f"HiveClient(queen={self.queen_host}:{self.port})"
