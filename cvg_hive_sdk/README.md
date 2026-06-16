# CVG Hive SDK

Post-Quantum Secured Distributed Intelligence Mesh - Python SDK

## Installation

```bash
pip install cvg-hive
```

Or from source:

```bash
git clone https://github.com/clearview-geographic/cvg-hive-enterprise
cd cvg-hive-enterprise
pip install -e .
```

## Quick Start

```python
from cvg_hive_sdk import HiveClient, PQCKeyPair

# Connect to the CVG Hive mesh
client = HiveClient()

# Verify the PQC invariant (works offline, no network needed)
result = client.verify()
print(result)

# Get mesh status
status = client.status()
print(status)

# List all nodes
nodes = client.nodes()
print(nodes)

# Get blockchain summary
chain = client.chain()
print(chain)

# Generate a PQC key pair
keypair = PQCKeyPair()
print(keypair.fingerprint)
```

## Join the Hive

```bash
curl -sL https://stargate.cleargeo.tech/qseal_onboard.py | python3 - join
```

## Features

- **Post-Quantum Cryptography**: 11 NIST FIPS 203/204/205 algorithms
- **Zero Dependencies**: Pure Python stdlib (no pip packages required for core)
- **Cosmic Seed Verification**: Deterministic hash verification on any machine
- **Mesh Status**: Query node status, blockchain, and mesh topology
- **Zero Trust**: Ed25519 hybrid identity, SHA3-512 invariant anchor

## Algorithms

| Algorithm | NIST Standard | Type |
|-----------|--------------|------|
| ML-KEM-512/768/1024 | FIPS 203 | Key Encapsulation |
| ML-DSA-44/65/87 | FIPS 204 | Digital Signature |
| SPHINCS+-128s/192s/256s | FIPS 205 | Hash Signature |
| Falcon-512/1024 | - | Lattice Signature |

## License

MIT - Clearview Geographic LLC (c) 2026
