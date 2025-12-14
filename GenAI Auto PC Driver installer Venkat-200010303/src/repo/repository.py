
import json
from pathlib import Path
from typing import Dict, Optional

class DriverRepository:
    def __init__(self, manifest_path: Path):
        self.manifest_path = manifest_path
        self.manifest = self._load_manifest()

    def _load_manifest(self) -> Dict:
        if not self.manifest_path.exists():
            return {'drivers': []}
        with open(self.manifest_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def find_by_class(self, cls: str) -> Optional[Dict]:
        for d in self.manifest.get('drivers', []):
            if d.get('class') == cls:
                return d
        return None

    def list_all(self):
        return self.manifest.get('drivers', [])
