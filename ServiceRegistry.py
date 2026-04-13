import json
import os
import pathlib
import typing
from datetime import datetime
from typing import Dict, List, Optional

import click
import docker
from rich.console import Console
from rich.table import Table
from rich import box

from docker.errors import DockerException

# File to persist service registry
REGISTRY_FILE = pathlib.Path(".devport_registry.json")
# Docker client pool
_docker_client: Optional[docker.DockerClient] = None


def get_docker_client() -> docker.DockerClient:
    """
    Retrieves the singleton Docker client instance.
    
    Returns:
        docker.DockerClient: Initialized Docker client.
        
    Raises:
        docker.errors.DockerException: If connection to Docker daemon fails.
    """
    global _docker_client
    if _docker_client is None:
        try:
            _docker_client = docker.from_env()
        except Exception as e:
            raise DockerException(f"Failed to connect to Docker daemon: {e}")