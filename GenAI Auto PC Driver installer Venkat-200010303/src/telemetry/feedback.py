
import json
from pathlib import Path
from typing import Dict

class FeedbackStore:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({'events': []})

    def _write(self, data: Dict):
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def _read(self) -> Dict:
        with open(self.path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def record(self, event: Dict):
        data = self._read()
        data['events'].append(event)
        self._write(data)
