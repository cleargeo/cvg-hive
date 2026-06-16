"""CVG Hive Node - Represents a single node in the mesh."""
from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class HiveNode:
    """
    Represents a single CVG Hive node.

    Attributes:
        node_id: Unique node identifier
        ip: Node IP address
        role: Node role (queen, forge, storage, etc.)
        mode: Mesh mode (mesh, hive_mind, etc.)
        gate_id: Ed25519 fingerprint (first 16 hex chars of SHA3-256 of pubkey)
        last_seen: ISO timestamp of last heartbeat
        mesh_id: Mesh identifier
        hive_mind: Whether hive-mind mode is active
    """
    node_id: str
    ip: str
    role: str = "node"
    mode: str = "mesh"
    gate_id: Optional[str] = None
    last_seen: Optional[str] = None
    mesh_id: str = "mesh-phase4-hivemind"
    hive_mind: bool = True
    tags: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict):
        """Create a HiveNode from a dictionary."""
        return cls(
            node_id=data.get("node_id", "unknown"),
            ip=data.get("ip", "0.0.0.0"),
            role=data.get("role", "node"),
            mode=data.get("mode", "mesh"),
            gate_id=data.get("gate_id"),
            last_seen=data.get("last_seen"),
            mesh_id=data.get("mesh_id", "mesh-phase4-hivemind"),
            hive_mind=data.get("hive_mind", True),
            tags=data.get("tags", []),
        )

    def is_enrolled(self):
        """Check if this node is fully enrolled."""
        return (
            self.gate_id is not None
            and self.gate_id != "pending-enrollment"
            and self.last_seen is not None
        )

    def __repr__(self):
        enrolled = "enrolled" if self.is_enrolled() else "pending"
        return f"HiveNode({self.node_id} @ {self.ip} [{enrolled}])"
