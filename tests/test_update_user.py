"""
Test suite for PUT and PATCH update user endpoints.

Tests cover:
- PUT update user (validate updated values)
- PATCH update user (validate partial updates)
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


class TestUpdateUser:
    """Test cases for PUT /users/:id endpoint."""
    
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_update_user_status_code(self, api_client, test_payloads, user_id):
        """Verify that PUT /users/:id returns 200 status code."""
        payload = test_payloads['update_user']
        response = api_client.put(f'/users/{user_id}', json=payload)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_update_user_validate_updated_values(self, api_client, test_payloads, user_id):
        """Validate that PUT /users/:id returns updated values correctly."""
        payload = test_payloads['update_user']
        response = api_client.put(f'/users/{user_id}', json=payload)
        assert response.status_code == 200
        
        data = response.json()
        
        # Validate response structure
        assert 'name' in data, "Response missing 'name' field"
        assert 'job' in data, "Response missing 'job' field"
        assert 'updatedAt' in data, "Response missing 'updatedAt' field"
        
        # Validate field types
        assert isinstance(data['name'], str), f"'name' should be str, got {type(data['name'])}"
        assert isinstance(data['job'], str), f"'job' should be str, got {type(data['job'])}"
        assert isinstance(data['updatedAt'], str), f"'updatedAt' should be str, got {type(data['updatedAt'])}"
        
        # Validate updated values match request payload
        assert data['name'] == payload['name'], f"Expected name '{payload['name']}', got '{data['name']}'"
        assert data['job'] == payload['job'], f"Expected job '{payload['job']}', got '{data['job']}'"
    
    @pytest.mark.parametrize("user_id,name,job", [
        (1, "Updated Name 1", "Updated Job 1"),
        (2, "Updated Name 2", "Updated Job 2")
    ])
    def test_update_user_with_different_payloads(self, api_client, user_id, name, job):
        """Test updating users with different payloads using parametrization."""
        payload = {"name": name, "job": job}
        response = api_client.put(f'/users/{user_id}', json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data['name'] == name
        assert data['job'] == job
        assert 'updatedAt' in data


class TestPatchUser:
    """Test cases for PATCH /users/:id endpoint."""
    
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_patch_user_status_code(self, api_client, test_payloads, user_id):
        """Verify that PATCH /users/:id returns 200 status code."""
        payload = test_payloads['patch_user']
        response = api_client.patch(f'/users/{user_id}', json=payload)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    @pytest.mark.parametrize("user_id", [1, 2])
    def test_patch_user_partial_update(self, api_client, test_payloads, user_id):
        """Validate that PATCH /users/:id supports partial updates."""
        payload = test_payloads['patch_user']
        response = api_client.patch(f'/users/{user_id}', json=payload)
        assert response.status_code == 200
        
        data = response.json()
        
        # Validate response structure
        assert 'name' in data, "Response missing 'name' field"
        assert 'updatedAt' in data, "Response missing 'updatedAt' field"
        
        # Validate updated value matches request payload
        assert data['name'] == payload['name'], f"Expected name '{payload['name']}', got '{data['name']}'"

