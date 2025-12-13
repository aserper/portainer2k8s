import pytest
from unittest.mock import MagicMock, patch
from portainer_tui import PortainerToK8sApp
from portainer_to_k8s import PortainerClient


@pytest.fixture
def mock_client():
    client = MagicMock(spec=PortainerClient)
    client.base_url = "http://mock-url"
    client.endpoint_id = 1
    client.session = MagicMock()
    return client


@pytest.mark.asyncio
async def test_app_instantiation():
    """Test that the app can be instantiated."""
    with patch("portainer_tui.config_exists", return_value=False):
        app = PortainerToK8sApp()
        assert app is not None
        assert app.title == "Portainer to Kubernetes Converter"


@pytest.mark.asyncio
async def test_app_with_mock_client(mock_client):
    """Test that the app can be set up with a mock client."""
    app = PortainerToK8sApp()
    app.client = mock_client
    assert app.client == mock_client
    assert app.client.base_url == "http://mock-url"
