
import typer
from rich import print
from ..logging_conf import logger
from ..config import settings
from ..detection import windows as win_det
from ..repo.repository import DriverRepository
from ..recommend.engine import RecommendationEngine
from ..install import windows as win_inst
from ..security.verify import verify_hash, vendor_allowed
from pathlib import Path
import json

app = typer.Typer(help="GenAI Auto PC Driver Installer")

@app.command()
def scan():
    """Scan devices and list installed drivers (Windows)."""
    try:
        devices = win_det.get_pnp_devices()
        print(devices)
        drivers = win_det.get_installed_drivers_dism()
        print(drivers)
    except Exception as e:
        logger.error(f"Scan failed: {e}")

@app.command()
def recommend(manifest: str = typer.Option('src/repo/manifests/sample.json', help="Path to driver manifest")):
    repo = DriverRepository(Path(manifest))
    eng = RecommendationEngine(repo.manifest)
    devices = win_det.get_pnp_devices()
    recs = []
    for d in devices:
        drv = eng.find_driver_for_device(d)
        if drv:
            recs.append({'device': d, 'driver': drv})
    print(json.dumps(recs, indent=2))

@app.command()
def install(inf: str = typer.Option(..., help="Path to INF"), sha256: str = typer.Option('', help="Expected SHA256"), vendor: str = typer.Option('', help="Driver vendor")):
    """Install driver by INF with optional hash & vendor checks."""
    if sha256:
        ok = verify_hash(inf, sha256)
        if not ok:
            typer.echo("[red]Hash verification failed[/red]")
            raise typer.Exit(code=1)
    if vendor and not vendor_allowed(vendor, settings.trusted_vendors):
        typer.echo("[red]Vendor not in allowlist[/red]")
        raise typer.Exit(code=1)
    success = win_inst.add_and_install_inf(inf)
    typer.echo("Success" if success else "Failed")

@app.command()
def chat(message: str, manifest: str = typer.Option('src/repo/manifests/sample.json')):
    from ..ai.local_stub import LocalStubProvider
    devices = win_det.get_pnp_devices()
    provider = LocalStubProvider()
    actions = provider.suggest_actions(message, devices)
    typer.echo(json.dumps(actions, indent=2))

if __name__ == "__main__":
    app()
