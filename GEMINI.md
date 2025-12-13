# Portainer to Kubernetes Converter

## Project Overview
This project is a dual-mode tool (CLI and TUI) designed to convert Docker containers running in Portainer into Kubernetes manifests (Deployment + Service). It bridges the gap between simple Docker container management and Kubernetes orchestration.

### Key Technologies
- **Language:** Python 3.8+
- **TUI Framework:** [Textual](https://textual.textualize.io/)
- **HTTP Client:** `requests`
- **YAML Handling:** `pyyaml`
- **Config:** `config.yaml` (managed by `config.py`)

## Building and Running

### Installation
Dependencies are managed via `pip`.
```bash
# Runtime dependencies
pip install -r requirements.txt

# Development dependencies (linting, testing)
pip install -r requirements-dev.txt
```

### Running the Application

**TUI Mode (Interactive):**
```bash
python3 portainer_tui.py
# OR
python3 portainer_to_k8s.py tui
```

**CLI Mode (Automation):**
```bash
python3 portainer_to_k8s.py cli --url <URL> --endpoint <ID> --container <NAME> --api-key <KEY>
```

## Development Conventions

### Code Style & Quality
- **Formatting:** Adhere to PEP 8. The project uses `black` for auto-formatting.
- **Linting:** Use `flake8` to enforce style and catch errors.
- **Type Hints:** Strictly use Python type hints. Validate with `mypy`.

### Testing
- **Framework:** `pytest` is the designated test runner (listed in `requirements-dev.txt`).
- **Current Status:** No test files currently exist. New features or bug fixes should include unit tests.

### Architecture
- **`portainer_to_k8s.py`:** Contains the core logic (`PortainerClient`, `build_k8s_documents`) and the CLI entry point.
- **`portainer_tui.py`:** Implements the Textual-based UI, importing core logic from `portainer_to_k8s.py`.
- **`config.py`:** Handles loading and saving configuration to `config.yaml`.

### Configuration
- The tool uses a `config.yaml` file to store Portainer credentials and settings.
- **Security:** Passwords are explicitly *not* saved to disk; only API keys or usernames are persisted.
