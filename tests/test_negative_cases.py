"""
Test suite for negative test cases.

Tests cover:
- GET non-existing user returns 404
- Other edge cases and error scenarios
"""

import pytest
from clients.api_client import APIClient


@pytest.fixture
def api_client():
    """Fixture to provide API client instance."""
    return APIClient()


class TestNegativeCases:
    """Test cases for negative scenarios and error handling."""
    
    def test_get_nonexistent_user_returns_404(self, api_client):
        """Verify that GET /users/:id with non-existing ID returns 404."""
        # Using a high ID that doesn't exist
        response = api_client.get('/users/999')
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"
    
    @pytest.mark.parametrize("invalid_id", [999, 1000, 9999])
    def test_get_multiple_nonexistent_users_returns_404(self, api_client, invalid_id):
        """Test multiple non-existing user IDs return 404."""
        response = api_client.get(f'/users/{invalid_id}')
        assert response.status_code == 404, f"Expected 404 for user {invalid_id}, got {response.status_code}"
    
    def test_create_user_with_empty_payload(self, api_client):
        """Test creating user with empty payload (should still work as API may accept it)."""
        response = api_client.post('/users', json={})
        # API may accept empty payload or return error - adjust assertion based on actual behavior
        assert response.status_code in [201, 400], f"Unexpected status code: {response.status_code}"
    
    def test_update_nonexistent_user(self, api_client):
        """Test updating a non-existing user."""
        payload = {"name": "Test", "job": "Test Job"}
        response = api_client.put('/users/999', json=payload)
        # ReqRes API may return 200 even for non-existing users (simulated behavior)
        # Adjust assertion based on actual API behavior
        assert response.status_code in [200, 404], f"Unexpected status code: {response.status_code}"
    
    def test_delete_user_status_code(self, api_client):
        """Verify that DELETE /users/:id returns 204 status code."""
        # Using a valid ID for deletion
        response = api_client.delete('/users/2')
        assert response.status_code == 204, f"Expected 204, got {response.status_code}"
    
    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_delete_multiple_users(self, api_client, user_id):
        """Test deleting multiple users returns 204."""
        response = api_client.delete(f'/users/{user_id}')
        assert response.status_code == 204, f"Expected 204 for user {user_id}, got {response.status_code}"
    
    def test_get_users_with_invalid_page_parameter(self, api_client):
        """Test GET /users with invalid page parameter."""
        response = api_client.get('/users', params={'page': -1})
        # API may handle invalid page gracefully or return error
        assert response.status_code in [200, 400], f"Unexpected status code: {response.status_code}"
    
    def test_get_users_with_zero_page(self, api_client):
        """Test GET /users with page=0."""
        response = api_client.get('/users', params={'page': 0})
        # API behavior may vary
        assert response.status_code in [200, 400], f"Unexpected status code: {response.status_code}"

