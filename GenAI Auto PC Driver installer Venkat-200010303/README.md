
# GenAI Auto PC Driver Installer

An end-to-end reference implementation for a **GenAI-assisted automatic PC driver installer**. 
It scans devices, recommends the right drivers, verifies driver packages, and automates installation — with a conversational interface.

> ⚠️ **Disclaimer**: Installing or updating drivers can affect system stability. Always test in a non-production environment first. Run with **Administrator** privileges on Windows.

## Key Features
- AI-assisted natural language requests ("Install latest graphics driver") via pluggable providers (Azure OpenAI or local stub).
- Device & driver discovery (Windows, basic Linux support).
- Driver recommendation engine based on manifests and simple heuristics.
- Secure install workflow with hash verification and vendor allowlists.
- CLI and REST API.
- Feedback loop to improve future recommendations.

## Architecture
```
src/
  app.py                # Main CLI orchestrator
  config.py             # Configuration management
  logging_conf.py       # Rich logging setup
  ai/
    provider.py         # Provider interface
    azure_openai.py     # Azure OpenAI provider (optional)
    local_stub.py       # Offline rule-based stub
    prompts.py          # System prompts & templates
  detection/
    base.py             # Common types
    windows.py          # Windows device & driver discovery
    linux.py            # Linux (basic) discovery
  recommend/
    engine.py           # Recommendation logic
  install/
    windows.py          # Windows driver install (pnputil/PowerShell)
    linux.py            # Linux install (DKMS/modprobe - stub)
  repo/
    repository.py       # Driver manifest management
    manifests/sample.json
  security/
    verify.py           # Hash & vendor checks
  telemetry/
    feedback.py         # Simple feedback persistence
  ui/
    cli.py              # CLI commands (Typer)
    api.py              # REST API (Flask)

tests/                 # Basic unit tests
requirements.txt       # Python deps
.env.example           # Environment configuration
LICENSE                # MIT License
```

## Prerequisites
- **Windows 10/11** with PowerShell and `pnputil` available (Admin).
- Python **3.10+**.
- Optional: Azure OpenAI access (provide env vars).

## Quick Start
```bash
# 1) Create & activate virtual environment
python -m venv .venv && . .venv/Scripts/activate  # Windows PowerShell
# or: source .venv/bin/activate                    # Linux/macOS

# 2) Install dependencies
pip install -r requirements.txt

# 3) Configure environment
cp .env.example .env
# Edit .env to set GENAI_PROVIDER=stub or azure_openai and add keys if needed.

# 4) Run CLI help
python -m src.app --help

# Scan devices (Windows)
python -m src.app scan

# Recommend drivers
python -m src.app recommend

# Install a driver by INF path (Admin)
python -m src.app install --inf C:\drivers\gpu\nv_disp.inf

# Conversational mode
python -m src.app chat "Install the latest graphics driver"

# Run REST API
python -m src.ui.api
```

## Notes
- Windows discovery uses `PowerShell Get-PnpDevice` and `DISM /online /get-drivers`.
- Installation uses `pnputil /add-driver <inf> /install`.
- Recommendation requires manifests (see `src/repo/manifests/sample.json`).

## Security
- Driver packages are verified via SHA-256 hashes from manifests.
- Vendor allowlist prevents untrusted sources.

## Extending
- Add real telemetry (e.g., SQLite), richer recommendation, and signature verification.
- Integrate enterprise repositories or WSUS/Windows Update API.

## License
MIT
