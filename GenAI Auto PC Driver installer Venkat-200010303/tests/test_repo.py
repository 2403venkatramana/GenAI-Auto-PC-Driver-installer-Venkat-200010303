
from src.repo.repository import DriverRepository
from pathlib import Path

def test_manifest_load():
    repo = DriverRepository(Path('src/repo/manifests/sample.json'))
    assert 'drivers' in repo.manifest
