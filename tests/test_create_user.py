"""
Test suite for POST create user endpoint.

Tests cover:
- POST create user (validate response structure)
"""

import pytest
import json
from pathlib import Path
from clients.api_client import APIClient


@pytest.fixture
def api_client():
    """Fixture to provide API client instance."""
    return APIClient()


@pytest.fixture
def test_payloads():
    """Load test payloads from JSON file."""
    data_file = Path(__file__).parent.parent / 'data' / 'test_payloads.json'
    with open(data_file, 'r') as f:
        return json.load(f)


class TestCreateUser:
    """Test cases for POST /users endpoint."""
    
    def test_create_user_status_code(self, api_client, test_payloads):
        """Verify that POST /users returns 201 status code."""
        payload = test_payloads['create_user']
        response = api_client.post('/users', json=payload)
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    
    def test_create_user_response_structure(self, api_client, test_payloads):
        """Validate the response structure of POST /users."""
        payload = test_payloads['create_user']
        response = api_client.post('/users', json=payload)
        assert response.status_code == 201
        
        data = response.json()
        
        # Validate response structure
        assert 'name' in data, "Response missing 'name' field"
        assert 'job' in data, "Response missing 'job' field"
        assert 'id' in data, "Response missing 'id' field"
        assert 'createdAt' in data, "Response missing 'createdAt' field"
        
        # Validate field types
        assert isinstance(data['name'], str), f"'name' should be str, got {type(data['name'])}"
        assert isinstance(data['job'], str), f"'job' should be str, got {type(data['job'])}"
        assert isinstance(data['id'], str), f"'id' should be str, got {type(data['id'])}"
        assert isinstance(data['createdAt'], str), f"'createdAt' should be str, got {type(data['createdAt'])}"
        
        # Validate values match request payload
        assert data['name'] == payload['name'], f"Expected name '{payload['name']}', got '{data['name']}'"
        assert data['job'] == payload['job'], f"Expected job '{payload['job']}', got '{data['job']}'"
    
    @pytest.mark.parametrize("name,job", [
        ("Alice Johnson", "Product Manager"),
        ("Bob Williams", "DevOps Engineer"),
        ("Charlie Brown", "Data Scientist")
    ])
    def test_create_user_with_different_payloads(self, api_client, name, job):
        """Test creating users with different payloads using parametrization."""
        payload = {"name": name, "job": job}
        response = api_client.post('/users', json=payload)
        
        assert response.status_code == 201
        data = response.json()
        assert data['name'] == name
        assert data['job'] == job
        assert 'id' in data
        assert 'createdAt' in data

