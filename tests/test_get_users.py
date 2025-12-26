"""
Test suite for GET user endpoints.

Tests cover:
- GET list of users (validate status code and schema)
- GET single user (validate fields and ID)
"""

import pytest
from clients.api_client import APIClient


@pytest.fixture
def api_client():
    """Fixture to provide API client instance."""
    return APIClient()


class TestGetUsersList:
    """Test cases for GET /users endpoint."""
    
    def test_get_users_list_status_code(self, api_client):
        """Verify that GET /users returns 200 status code."""
        response = api_client.get('/users')
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    def test_get_users_list_schema(self, api_client):
        """Validate the schema structure of GET /users response."""
        response = api_client.get('/users')
        assert response.status_code == 200
        
        data = response.json()
        
        # Validate top-level structure
        assert 'page' in data, "Response missing 'page' field"
        assert 'per_page' in data, "Response missing 'per_page' field"
        assert 'total' in data, "Response missing 'total' field"
        assert 'total_pages' in data, "Response missing 'total_pages' field"
        assert 'data' in data, "Response missing 'data' field"
        
        # Validate field types
        assert isinstance(data['page'], int), f"'page' should be int, got {type(data['page'])}"
        assert isinstance(data['per_page'], int), f"'per_page' should be int, got {type(data['per_page'])}"
        assert isinstance(data['total'], int), f"'total' should be int, got {type(data['total'])}"
        assert isinstance(data['total_pages'], int), f"'total_pages' should be int, got {type(data['total_pages'])}"
        assert isinstance(data['data'], list), f"'data' should be list, got {type(data['data'])}"
        
        # Validate user object structure if data exists
        if data['data']:
            user = data['data'][0]
            assert 'id' in user, "User object missing 'id' field"
            assert 'email' in user, "User object missing 'email' field"
            assert 'first_name' in user, "User object missing 'first_name' field"
            assert 'last_name' in user, "User object missing 'last_name' field"
            assert 'avatar' in user, "User object missing 'avatar' field"
            
            # Validate user field types
            assert isinstance(user['id'], int), f"'id' should be int, got {type(user['id'])}"
            assert isinstance(user['email'], str), f"'email' should be str, got {type(user['email'])}"
            assert isinstance(user['first_name'], str), f"'first_name' should be str, got {type(user['first_name'])}"
            assert isinstance(user['last_name'], str), f"'last_name' should be str, got {type(user['last_name'])}"
            assert isinstance(user['avatar'], str), f"'avatar' should be str, got {type(user['avatar'])}"
    
    @pytest.mark.parametrize("page", [1, 2])
    def test_get_users_list_with_pagination(self, api_client, page):
        """Test GET /users with pagination parameters."""
        response = api_client.get('/users', params={'page': page})
        assert response.status_code == 200
        
        data = response.json()
        assert data['page'] == page, f"Expected page {page}, got {data['page']}"
        assert isinstance(data['data'], list), "Data should be a list"


class TestGetSingleUser:
    """Test cases for GET /users/:id endpoint."""
    
    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_get_single_user_status_code(self, api_client, user_id):
        """Verify that GET /users/:id returns 200 status code."""
        response = api_client.get(f'/users/{user_id}')
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_get_single_user_fields(self, api_client, user_id):
        """Validate fields and ID in GET /users/:id response."""
        response = api_client.get(f'/users/{user_id}')
        assert response.status_code == 200
        
        data = response.json()
        
        # Validate response structure
        assert 'data' in data, "Response missing 'data' field"
        
        user = data['data']
        
        # Validate user ID matches requested ID
        assert user['id'] == user_id, f"Expected user ID {user_id}, got {user['id']}"
        
        # Validate required fields exist
        assert 'id' in user, "User missing 'id' field"
        assert 'email' in user, "User missing 'email' field"
        assert 'first_name' in user, "User missing 'first_name' field"
        assert 'last_name' in user, "User missing 'last_name' field"
        assert 'avatar' in user, "User missing 'avatar' field"
        
        # Validate field types
        assert isinstance(user['id'], int), f"'id' should be int, got {type(user['id'])}"
        assert isinstance(user['email'], str), f"'email' should be str, got {type(user['email'])}"
        assert isinstance(user['first_name'], str), f"'first_name' should be str, got {type(user['first_name'])}"
        assert isinstance(user['last_name'], str), f"'last_name' should be str, got {type(user['last_name'])}"
        assert isinstance(user['avatar'], str), f"'avatar' should be str, got {type(user['avatar'])}"
        
        # Validate email format (basic check)
        assert '@' in user['email'], f"Email should contain '@', got {user['email']}"
        
        # Validate avatar is a URL (basic check)
        assert user['avatar'].startswith('http'), f"Avatar should be a URL, got {user['avatar']}"

