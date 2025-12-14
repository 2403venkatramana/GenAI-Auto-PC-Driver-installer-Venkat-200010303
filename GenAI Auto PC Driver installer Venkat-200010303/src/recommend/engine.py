
from typing import Dict, List, Optional

class RecommendationEngine:
    def __init__(self, manifest: Dict):
        self.manifest = manifest

    def target_version_for_class(self, cls: str) -> Optional[str]:
        drivers = self.manifest.get('drivers', [])
        for d in drivers:
            if d.get('class') == cls:
                return d.get('version')
        return None

    def find_driver_for_device(self, device: Dict) -> Optional[Dict]:
        cls = device.get('Class')
        vendor = device.get('Manufacturer')
        for d in self.manifest.get('drivers', []):
            if d.get('class') == cls and (vendor in d.get('vendors', []) or not d.get('vendors')):
                return d
        return None
