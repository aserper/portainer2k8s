import os
import sys
import pytest
import yaml
from typing import Any, Dict, Optional

# Add parent directory to path so we can import portainer modules
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Path to the test configuration file
TEST_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "test_config.yaml")


def load_test_config() -> Optional[Dict[str, Any]]:
    """Load the test configuration if it exists."""
    if not os.path.exists(TEST_CONFIG_PATH):
        return None

    try:
        with open(TEST_CONFIG_PATH, "r") as f:
            return yaml.safe_load(f)
    except Exception:
        return None


@pytest.fixture(scope="session")
def test_config():
    """Fixture to provide the test configuration."""
    config = load_test_config()
    if not config:
        return None
    return config


@pytest.fixture
def integration_config(test_config):
    """Fixture that skips the test if integration tests are not configured."""
    if not test_config:
        pytest.skip(
            "test_config.yaml not found. Copy tests/test_config.yaml.example to tests/test_config.yaml to run integration tests."
        )

    if not test_config.get("run_integration_tests"):
        pytest.skip("Integration tests are disabled in test_config.yaml")

    portainer = test_config.get("portainer", {})
    if not portainer.get("url"):
        pytest.skip("Portainer URL not configured in test_config.yaml")

    return portainer
