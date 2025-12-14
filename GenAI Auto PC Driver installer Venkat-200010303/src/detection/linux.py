
import subprocess
from typing import List, Dict

def list_pci_devices() -> List[Dict[str, str]]:
    try:
        out = subprocess.run(['lspci'], capture_output=True, text=True)
        if out.returncode != 0:
            return []
        lines = out.stdout.splitlines()
        items = []
        for line in lines:
            parts = line.split(':', 1)
            if len(parts) == 2:
                items.append({'Bus': parts[0].strip(), 'Desc': parts[1].strip()})
        return items
    except Exception:
        return []
