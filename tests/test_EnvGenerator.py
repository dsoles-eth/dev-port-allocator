import pytest
from unittest.mock import patch, MagicMock, mock_open
import EnvGenerator
import sys

# Fixtures
@pytest.fixture
def mock_api_response():
    response = MagicMock()
    response.status_code = 200
    response