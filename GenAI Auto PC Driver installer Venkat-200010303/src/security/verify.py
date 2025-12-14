
import hashlib
from typing import Optional

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def verify_hash(path: str, expected_sha256: Optional[str]) -> bool:
    if not expected_sha256:
        return False
    return sha256_file(path).lower() == expected_sha256.lower()

def vendor_allowed(vendor: str, allowlist: list[str]) -> bool:
    return vendor in allowlist
