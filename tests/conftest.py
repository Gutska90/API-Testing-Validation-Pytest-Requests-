"""
Pytest configuration and shared fixtures.

This file makes fixtures available to all test files without explicit imports.
"""

import os
import pytest
import json
from pathlib import Path
from clients.api_client import APIClient
from clients.mock_client import MockAPIClient


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "use_mock: Use mock API client instead of real API"
    )


@pytest.fixture(scope="session")
def use_mock_api():
    """
    Determine if mock API should be used.
    
    Can be controlled via environment variable USE_MOCK_API=1
    or pytest marker @pytest.mark.use_mock
    """
    return os.getenv('USE_MOCK_API', '0') == '1'


@pytest.fixture(scope="session")
def api_client(use_mock_api, request):
    """
    Session-scoped API client fixture.
    
    Creates a single API client instance for the entire test session.
    Uses mock client if USE_MOCK_API=1 or @pytest.mark.use_mock marker is set.
    This is efficient for API testing as it reuses the same session.
    """
    # Check if test has use_mock marker
    if request.node.get_closest_marker("use_mock") or use_mock_api:
        return MockAPIClient()
    return APIClient()


@pytest.fixture(scope="session")
def test_payloads():
    """
    Session-scoped fixture to load test payloads from JSON file.
    
    Loads test data once per test session for efficiency.
    """
    data_file = Path(__file__).parent.parent / 'data' / 'test_payloads.json'
    with open(data_file, 'r') as f:
        return json.load(f)

