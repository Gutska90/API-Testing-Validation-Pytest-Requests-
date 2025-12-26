"""
Pytest configuration and shared fixtures.

This file makes fixtures available to all test files without explicit imports.
"""

import pytest
from clients.api_client import APIClient


@pytest.fixture(scope="session")
def api_client():
    """
    Session-scoped API client fixture.
    
    Creates a single API client instance for the entire test session.
    This is efficient for API testing as it reuses the same session.
    """
    return APIClient()

