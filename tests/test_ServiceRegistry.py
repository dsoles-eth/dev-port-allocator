from unittest.mock import patch, MagicMock
import pytest
import ServiceRegistry
import pathlib
from docker.errors import DockerException


@pytest.fixture(autouse=True)
def reset_docker_singleton():
    """Ensure the singleton Docker client is reset before each test."""
    original_value = ServiceRegistry._docker_client
    try:
        ServiceRegistry._docker_client = None
        yield
    finally:
        ServiceRegistry._docker_client = original_value


class TestGetDockerClient:
    @patch.object(ServiceRegistry, 'docker')
    def test_returns_client_on_first_call(self, mock_docker_module):
        """Test that get_docker_client successfully initializes and returns a client."""
        mock_client_instance = MagicMock()
        mock_docker_module.from_env.return_value = mock_client_instance

        client = Service