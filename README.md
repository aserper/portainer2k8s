# Portainer to Kubernetes Converter

![Portainer to K8s Logo](logo.png)

[![Tests](https://img.shields.io/github/actions/workflow/status/aserper/portainer2k8s/tests.yml?style=for-the-badge&logo=github&label=Tests)](https://github.com/aserper/portainer2k8s/actions/workflows/tests.yml)
[![GHCR](https://img.shields.io/badge/ghcr.io-portainer2k8s-blue?style=for-the-badge&logo=docker&logoColor=white)](https://github.com/aserper/portainer2k8s/pkgs/container/portainer2k8s)
[![Supported Python versions](https://img.shields.io/badge/python-3.8%20%7C%203.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[![GitHub stars](https://img.shields.io/github/stars/aserper/portainer2k8s.svg?style=social)](https://github.com/aserper/portainer2k8s)
[![GitHub forks](https://img.shields.io/github/forks/aserper/portainer2k8s.svg?style=social)](https://github.com/aserper/portainer2k8s/fork)

This tool converts Docker containers managed by Portainer into Kubernetes manifests (Deployment + Service). It supports both an interactive terminal UI (TUI) and a command-line interface (CLI) for automation.

## Installation

### Option 1: Local Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/aserper/portainer2k8s.git
    cd portainer2k8s
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Option 2: Docker Container

Pull and run the pre-built Docker image from GitHub Container Registry:

```bash
docker run -it ghcr.io/aserper/portainer2k8s:latest
```

**With persistent configuration:**

```bash
docker run -it -v ~/.portainer2k8s:/app/config \
  ghcr.io/aserper/portainer2k8s:latest
```

This mounts a local directory to persist your `config.yaml` between runs.

**Building locally:**

```bash
docker build -t portainer2k8s .
docker run -it portainer2k8s
```

## Usage

### Interactive Mode (TUI)

Run the interactive tool to connect to Portainer, browse endpoints, and select containers to export.

```bash
python3 portainer_tui.py
```

The first run will prompt you for your Portainer URL and credentials.

### CLI Mode

Use the CLI for direct conversion or scripting.

```bash
python3 portainer_to_k8s.py cli --url <URL> --container <NAME_OR_ID> --api-key <KEY>
```

**Example:**

```bash
python3 portainer_to_k8s.py cli \
  --url https://portainer.local \
  --container my-app \
  --namespace production \
  --api-key "your-api-key"
```

## Configuration

Connection settings are stored in `config.yaml`. This file is created automatically by the TUI or can be created manually.

```yaml
portainer:
  url: "https://portainer.local"
  endpoint_id: 1
  auth:
    method: "api_key"
    api_key: "your-api-key"
```

## Development

### Running Tests Locally

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage report
pytest --cov=.

# Run specific test file
pytest tests/test_endpoints.py
```

### Code Quality

```bash
# Lint with flake8
flake8 .

# Format check with black
black --check .

# Type check with mypy
mypy *.py
```

## License

MIT License