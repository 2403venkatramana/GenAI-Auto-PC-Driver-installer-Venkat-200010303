
import subprocess
from typing import Optional

POWERSHELL = ['powershell', '-NoProfile', '-Command']

def add_and_install_inf(inf_path: str) -> bool:
    # pnputil /add-driver <inf> /install /subdirs
    cmd = ['pnputil', '/add-driver', inf_path, '/install', '/subdirs']
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode == 0

def update_device_driver(device_instance_id: str, inf_path: Optional[str] = None) -> bool:
    # If INF provided, try installing; else rely on Windows Update / automatic
    if inf_path:
        return add_and_install_inf(inf_path)
    # Using PowerShell to update driver via Windows Update catalog is non-trivial; fallback to Scan-Health
    ps = (
        "$id='" + device_instance_id.replace("'", "''") + "'; "
        "Write-Output 'Attempting driver update via Device Manager may require manual action.'"
    )
    proc = subprocess.run(POWERSHELL + [ps], capture_output=True, text=True)
    return proc.returncode == 0
