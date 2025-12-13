import pytest
from unittest.mock import MagicMock, patch
from portainer_tui import PortainerToK8sApp, ContainerSelectScreen, ConfigureScreen
from portainer_to_k8s import PortainerClient

@pytest.fixture
def mock_client():
    client = MagicMock(spec=PortainerClient)
    client.base_url = "http://mock-url"
    client.endpoint_id = 1
    client.session = MagicMock()
    return client

@pytest.mark.asyncio
async def test_app_startup_no_config(tmp_path):
    """Test that app starts with ConfigWizard if no config exists."""
    with patch("portainer_tui.config_exists", return_value=False):
        app = PortainerToK8sApp()
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause(0.5)
            # Check for a widget specific to the wizard
            assert pilot.app.query_one("ConfigWizardScreen") is not None
            assert pilot.app.query_one("#wizard-title").renderable == "⚙️ Configuration Wizard"

@pytest.mark.asyncio
async def test_container_list_population(mock_client):
    """Test that the container list populates correctly."""
    
    # Mock the API response for containers
    mock_containers = [
        {"Id": "1234567890ab", "Names": ["/test-container"], "State": "running"},
        {"Id": "abcdef123456", "Names": ["/other-container"], "State": "stopped"},
    ]
    mock_response = MagicMock()
    mock_response.json.return_value = mock_containers
    mock_response.status_code = 200
    mock_client.session.get.return_value = mock_response
    
    app = PortainerToK8sApp()
    app.client = mock_client
    
    async with app.run_test(size=(120, 40)) as pilot:
        # Manually push the screen as if we just connected
        await pilot.app.push_screen(ContainerSelectScreen())
        
        # Allow time for on_mount to fire and the worker to finish
        await pilot.pause(0.5) 
        
        # Check if the list is populated
        option_list = pilot.app.query_one("#containers")
        assert option_list.option_count == 2
        
        mock_client.session.get.assert_called_with(
            "http://mock-url/api/endpoints/1/docker/containers/json",
            params={"all": True},
            timeout=15
        )

@pytest.mark.asyncio
async def test_navigation_to_configure(mock_client):
    """Test navigating from list to configure screen."""
    mock_containers = [
        {"Id": "1234567890ab", "Names": ["/test-container"], "State": "running"},
    ]
    mock_response = MagicMock()
    mock_response.json.return_value = mock_containers
    mock_client.session.get.return_value = mock_response
    
    app = PortainerToK8sApp()
    app.client = mock_client
    
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.app.push_screen(ContainerSelectScreen())
        await pilot.pause(0.5)
        
        # Select the first item by highlighting it
        option_list = pilot.app.query_one("#containers")
        # Ensure something is highlighted
        if option_list.highlighted is None:
             option_list.highlighted = 0
             
        await pilot.pause(0.2)
        
        await pilot.click("#btn-export")
        await pilot.pause(0.5)
        
        # Should now be on ConfigureScreen
        assert pilot.app.query_one("ConfigureScreen") is not None
        assert app.selected_container_id == "1234567890ab"
