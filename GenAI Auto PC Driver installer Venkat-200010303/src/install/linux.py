
import subprocess

def install_deb_package(path: str) -> bool:
    try:
        proc = subprocess.run(['sudo', 'dpkg', '-i', path], capture_output=True, text=True)
        return proc.returncode == 0
    except Exception:
        return False
