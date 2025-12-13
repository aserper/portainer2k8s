import pytest
from portainer_to_k8s import PortainerClient

def test_client_connection(integration_config):
    """Test that we can connect to Portainer and authenticate."""
    url = integration_config["url"]
    endpoint = integration_config["endpoint_id"]
    api_key = integration_config.get("api_key")
    username = integration_config.get("username")
    password = integration_config.get("password")

    client = PortainerClient(
        base_url=url,
        endpoint_id=endpoint,
        api_key=api_key,
        username=username,
        password=password
    )
    
    # Verify we can make a simple authenticated call
    # We'll try to fetch the endpoint info or Docker info
    response = client.session.get(
        f"{client.base_url}/api/endpoints/{client.endpoint_id}/docker/info",
        timeout=10
    )
    
    # Note: Some endpoints might return 204 or 200 depending on version/config
    # but 401/403 would definitely be a failure
    assert response.status_code in (200, 204), f"Failed to connect: {response.status_code} {response.text}"

def test_list_containers(integration_config):
    """Test that we can list containers."""
    url = integration_config["url"]
    endpoint = integration_config["endpoint_id"]
    api_key = integration_config.get("api_key")
    username = integration_config.get("username")
    password = integration_config.get("password")

    client = PortainerClient(
        base_url=url,
        endpoint_id=endpoint,
        api_key=api_key,
        username=username,
        password=password
    )
    
    # This mirrors the call made in the TUI's ContainerSelectScreen
    response = client.session.get(
        f"{client.base_url}/api/endpoints/{client.endpoint_id}/docker/containers/json",
        params={"all": True},
        timeout=15,
    )
    
    assert response.status_code == 200, f"Failed to list containers: {response.status_code} {response.text}"
    containers = response.json()
    assert isinstance(containers, list), "Response should be a list of containers"
    
    # If there are containers, verify they have expected fields
    if containers:
        container = containers[0]
        assert "Id" in container
        assert "Names" in container

def test_resolve_container_id(integration_config):
    """Test resolving a container ID (requires at least one container)."""
    url = integration_config["url"]
    endpoint = integration_config["endpoint_id"]
    api_key = integration_config.get("api_key")
    username = integration_config.get("username")
    password = integration_config.get("password")

    client = PortainerClient(
        base_url=url,
        endpoint_id=endpoint,
        api_key=api_key,
        username=username,
        password=password
    )

    # First get a real container
    response = client.session.get(
        f"{client.base_url}/api/endpoints/{client.endpoint_id}/docker/containers/json",
        params={"all": True}
    )
    containers = response.json()
    
    if not containers:
        pytest.skip("No containers found on endpoint to test resolution")
        
    target = containers[0]
    target_id = target["Id"]
    target_name = target["Names"][0].lstrip("/")
    
    # Test resolution by full ID
    resolved = client.resolve_container_id(target_id)
    assert resolved == target_id
    
    # Test resolution by short ID (first 12 chars)
    resolved_short = client.resolve_container_id(target_id[:12])
    assert resolved_short == target_id
    
    # Test resolution by name
    resolved_name = client.resolve_container_id(target_name)
    assert resolved_name == target_id
