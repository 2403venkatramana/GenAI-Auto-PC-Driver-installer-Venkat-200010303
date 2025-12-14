
import subprocess, json, re
from typing import List, Dict
from .base import DeviceInfo

POWERSHELL = ['powershell', '-NoProfile', '-Command']

def _run_ps(script: str) -> str:
    proc = subprocess.run(POWERSHELL + [script], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip())
    return proc.stdout

def get_pnp_devices() -> List[DeviceInfo]:
    script = (
        "Get-PnpDevice -PresentOnly | Select-Object InstanceId, FriendlyName, Class, Status, Manufacturer | "
        "ConvertTo-Json -Depth 3"
    )
    out = _run_ps(script)
    try:
        data = json.loads(out)
        if isinstance(data, dict):
            data = [data]
        return data
    except Exception:
        return []

def get_installed_drivers_dism() -> List[Dict[str, str]]:
    # DISM output parsing
    proc = subprocess.run(['dism', '/online', '/get-drivers'], capture_output=True, text=True)
    if proc.returncode != 0:
        return []
    text = proc.stdout
    blocks = re.split(r"
\s*-+\s*
", text)
    drivers = []
    for b in blocks:
        inf_match = re.search(r"Published Name\s*:\s*(.+)", b)
        prov_match = re.search(r"Driver Provider\s*:\s*(.+)", b)
        cls_match = re.search(r"Class Name\s*:\s*(.+)", b)
        ver_match = re.search(r"Driver Version\s*:\s*(.+)", b)
        if inf_match:
            drivers.append({
                'InfName': inf_match.group(1).strip(),
                'Provider': (prov_match.group(1).strip() if prov_match else ''),
                'Class': (cls_match.group(1).strip() if cls_match else ''),
                'Version': (ver_match.group(1).strip() if ver_match else '')
            })
    return drivers

def get_outdated_devices(devices: List[DeviceInfo], repo_versions: Dict[str, str]) -> List[DeviceInfo]:
    # Compare device class versions against repo target versions (simplified heuristic)
    outdated = []
    for d in devices:
        cls = d.get('Class')
        cur = d.get('DriverVersion')
        target = repo_versions.get(cls)
        if cls and target and cur and cur != target:
            outdated.append(d)
    return outdated
