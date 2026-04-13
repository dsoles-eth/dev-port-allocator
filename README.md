# DevPort Allocator

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/dev-port-allocator.svg)](https://badge.fury.io/py/dev-port-allocator)
[![Stars](https://img.shields.io/github/stars/placeholder/DevPort-Allocator?style=social)](https://github.com/placeholder/DevPort-Allocator)

**dev-port-allocator** is a lightweight CLI tool designed to manage port allocations for local development services, preventing port conflicts when running multiple backend services and containers simultaneously.

## Overview

DevPort Allocator streamlines the local development environment by intelligently scanning, reserving, and verifying network ports. Built for backend developers and DevOps engineers, it eliminates the common friction of "Port already in use" errors. With native support for Docker integration and environment variable generation, it ensures your local stack runs smoothly, reliably, and in isolation.

## Features

- **🚀 Real-Time Port Scanning**: Instantly identifies available ports on the local system.
- **🔒 Port Reservation System**: Maintains a local lockfile to track and prevent port collisions for running services.
- **🤖 Conflict Resolution**: Automatically detects port collisions and suggests safe alternative assignments.
- **🌍 Environment Integration**: Generates and exports compatible environment variables (`.env`) automatically.
- **🏥 Health Verification**: Verifies allocated ports are listening and associated services are active.
- **🐳 Docker Compose Export**: Outputs ready-to-use `docker-compose.yml` snippets or CLI commands for immediate deployment.
- **✨ Rich CLI UI**: Leverages the `rich` library for beautiful, color-coded output and status indicators.

## Installation

Install the package via PyPI. This requires Python 3.8 or higher.

```bash
pip install dev-port-allocator
```

Ensure you have `docker` installed and the Docker daemon is running for full functionality.

## Quick Start

Here is a basic workflow to allocate a port for a backend service and export it to your environment.

```bash
# Allocate a port for a 'backend-api' service
$ dev-port allocate backend-api --port 8000

# Output
[SUCCESS] Port 8000 allocated for backend-api
[INFO] Service Registry updated.
[INFO] .env variables generated.

# Check allocated ports
$ dev-port status

# Output
Service         | Port   | Protocol | Status
----------------|--------|----------|--------
backend-api     | 8000   | tcp      | Active
```

## Usage

The CLI provides several subcommands to manage the lifecycle of port allocations.

### Reserve a Port
```bash
# Reserve a specific port for a named service
dev-port reserve <service_name> --port <number> --protocol [tcp|udp]
```

### Check Port Availability
```bash
# Scan for available ports in a range
dev-port scan --start 8000 --end 9000
```

### View Allocations
```bash
# List all active reservations
dev-port status
```

### Generate Configuration
```bash
# Export a Docker Compose file snippet based on current allocations
dev-port export compose --output docker-compose.yml
```

### Check Service Health
```bash
# Verify if the allocated port is actually listening
dev-port health <service_name>
```

### Get Help
```bash
dev-port --help
```

## Architecture

The tool is modular, allowing for ext