# Contributing to CVG Hive

Thank you for your interest in contributing to the CVG Hive — the post-quantum secured distributed intelligence mesh.

## Code of Conduct

This project adheres to a zero-trust, transparent development model. All contributions are visible, auditable, and signed.

## How to Contribute

### 1. Fork and Clone
```bash
git clone https://github.com/clearview-geographic/cvg-hive.git
cd cvg-hive
```

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes
- Follow the existing code style
- Add tests for new functionality
- Ensure all PQC operations use NIST FIPS 203/204/205 algorithms
- Document any new public APIs

### 4. Test Locally
```bash
# Run the test suite
python -m pytest tests/

# Verify PQC operations
python -m cvg_hive_sdk.crypto --verify

# Run the public gate health checks
python -m stargate_hive.services.health_service
```

### 5. Submit a Pull Request
- Ensure your PR description explains the change and its purpose
- Reference any related issues
- All PRs require review and signature verification

## Development Guidelines

### Cryptography
- Only use NIST FIPS 203/204/205 approved algorithms
- ML-KEM (FIPS 203) for key encapsulation
- ML-DSA (FIPS 204) for digital signatures
- SLH-DSA (FIPS 205) for stateless hash-based signatures
- Ed25519 as hybrid transitional identity (per NIST guidance)

### Architecture
- Zero-trust: no implicit trust between nodes
- All communications PQC-encrypted
- All events logged to immutable blockchain
- Session persistence across 8B node mesh

### Code Style
- Python 3.10+ type hints required
- Async/await for all I/O operations
- Comprehensive docstrings for public APIs
- No external dependencies beyond stdlib for core crypto

## Security

### Reporting Vulnerabilities
Email security@cleargeo.tech with:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

All reports are acknowledged within 24 hours.

### PQC Algorithm Updates
When NIST finalizes new standards:
1. Add new algorithm alongside existing (hybrid mode)
2. Deprecate old algorithm after 12-month transition
3. Update all node configurations via fleet ceremony

## Release Process

1. Version follows semantic versioning (MAJOR.MINOR.PATCH)
2. All releases tagged and signed with Ed25519
3. Changelog updated with cryptographic verification hashes
4. Docker images pushed to GHCR with SBOM

## Community

- Discussions: GitHub Discussions
- Security: security@cleargeo.tech
- Enterprise: enterprise@cleargeo.tech

---

*Per Ardua ad Astra — Through Adversity to the Stars*