"""
Mock API Client for testing when external API is unavailable.

This module provides mock responses that simulate the ReqRes API behavior,
allowing tests to run even when the external API is blocked or unavailable.
"""

import json
from typing import Dict, Any, Optional
from unittest.mock import Mock
import requests


class MockAPIClient:
    """Mock API client that simulates ReqRes API responses."""
    
    BASE_URL = "https://reqres.in/api"
    
    def __init__(self, base_url: Optional[str] = None):
        """Initialize the mock API client."""
        self.base_url = base_url or self.BASE_URL
        self._mock_responses = self._create_mock_responses()
    
    def _create_mock_responses(self) -> Dict[str, Any]:
        """Create mock response data."""
        return {
            'users_list': {
                'page': 1,
                'per_page': 6,
                'total': 12,
                'total_pages': 2,
                'data': [
                    {
                        'id': 1,
                        'email': 'george.bluth@reqres.in',
                        'first_name': 'George',
                        'last_name': 'Bluth',
                        'avatar': 'https://reqres.in/img/faces/1-image.jpg'
                    },
                    {
                        'id': 2,
                        'email': 'janet.weaver@reqres.in',
                        'first_name': 'Janet',
                        'last_name': 'Weaver',
                        'avatar': 'https://reqres.in/img/faces/2-image.jpg'
                    }
                ]
            },
            'user_1': {
                'data': {
                    'id': 1,
                    'email': 'george.bluth@reqres.in',
                    'first_name': 'George',
                    'last_name': 'Bluth',
                    'avatar': 'https://reqres.in/img/faces/1-image.jpg'
                }
            },
            'user_2': {
                'data': {
                    'id': 2,
                    'email': 'janet.weaver@reqres.in',
                    'first_name': 'Janet',
                    'last_name': 'Weaver',
                    'avatar': 'https://reqres.in/img/faces/2-image.jpg'
                }
            },
            'user_3': {
                'data': {
                    'id': 3,
                    'email': 'emma.wong@reqres.in',
                    'first_name': 'Emma',
                    'last_name': 'Wong',
                    'avatar': 'https://reqres.in/img/faces/3-image.jpg'
                }
            },
            'create_user': {
                'name': 'John Doe',
                'job': 'Software Engineer',
                'id': '123',
                'createdAt': '2024-12-25T22:00:00.000Z'
            },
            'update_user': {
                'name': 'Jane Smith',
                'job': 'Senior QA Engineer',
                'updatedAt': '2024-12-25T22:00:00.000Z'
            }
        }
    
    def _create_mock_response(self, status_code: int, json_data: Any = None) -> requests.Response:
        """Create a mock Response object."""
        mock_response = Mock(spec=requests.Response)
        mock_response.status_code = status_code
        if json_data:
            mock_response.json.return_value = json_data
            mock_response.text = json.dumps(json_data)
        else:
            mock_response.json.return_value = {}
            mock_response.text = ''
        mock_response.headers = {'Content-Type': 'application/json'}
        return mock_response
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """Mock GET request."""
        if endpoint == '/users':
            page = params.get('page', 1) if params else 1
            if page == 1:
                return self._create_mock_response(200, self._mock_responses['users_list'])
            else:
                # Return empty list for page 2+
                data = self._mock_responses['users_list'].copy()
                data['page'] = page
                data['data'] = []
                return self._create_mock_response(200, data)
        
        elif endpoint.startswith('/users/'):
            user_id = endpoint.split('/')[-1]
            
            # Simulate 404 for non-existent users
            if int(user_id) > 3:
                mock_response = Mock(spec=requests.Response)
                mock_response.status_code = 404
                mock_response.json.return_value = {}
                mock_response.text = '{}'
                mock_response.headers = {'Content-Type': 'application/json'}
                return mock_response
            
            # Return user data
            if user_id == '1':
                return self._create_mock_response(200, self._mock_responses['user_1'])
            elif user_id == '2':
                return self._create_mock_response(200, self._mock_responses['user_2'])
            elif user_id == '3':
                return self._create_mock_response(200, self._mock_responses['user_3'])
        
        # Default 404
        return self._create_mock_response(404, {})
    
    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Mock POST request."""
        if endpoint == '/users':
            # Simulate successful user creation
            response_data = self._mock_responses['create_user'].copy()
            if json:
                response_data['name'] = json.get('name', response_data['name'])
                response_data['job'] = json.get('job', response_data['job'])
            return self._create_mock_response(201, response_data)
        
        return self._create_mock_response(404, {})
    
    def put(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Mock PUT request."""
        if endpoint.startswith('/users/'):
            response_data = self._mock_responses['update_user'].copy()
            if json:
                response_data['name'] = json.get('name', response_data['name'])
                response_data['job'] = json.get('job', response_data['job'])
            return self._create_mock_response(200, response_data)
        
        return self._create_mock_response(404, {})
    
    def patch(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Mock PATCH request."""
        if endpoint.startswith('/users/'):
            response_data = self._mock_responses['update_user'].copy()
            if json:
                if 'name' in json:
                    response_data['name'] = json['name']
                if 'job' in json:
                    response_data['job'] = json['job']
            return self._create_mock_response(200, response_data)
        
        return self._create_mock_response(404, {})
    
    def delete(self, endpoint: str) -> requests.Response:
        """Mock DELETE request."""
        if endpoint.startswith('/users/'):
            # Return 204 No Content for successful deletion
            mock_response = Mock(spec=requests.Response)
            mock_response.status_code = 204
            mock_response.text = ''
            mock_response.headers = {}
            return mock_response
        
        return self._create_mock_response(404, {})

