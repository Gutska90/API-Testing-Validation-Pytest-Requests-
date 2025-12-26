"""
Centralized API Client for ReqRes API testing.

This module provides a reusable API client that handles:
- HTTP requests (GET, POST, PUT, DELETE)
- Request/response logging on failures
- Error handling
- Base URL configuration
"""

import logging
import requests
from typing import Dict, Any, Optional


logger = logging.getLogger(__name__)


class APIClient:
    """Centralized API client for making HTTP requests to ReqRes API."""
    
    BASE_URL = "https://reqres.in/api"
    
    def __init__(self, base_url: Optional[str] = None):
        """
        Initialize the API client.
        
        Args:
            base_url: Optional base URL override (defaults to BASE_URL)
        """
        self.base_url = base_url or self.BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'QA-API-Testing-Pytest/1.0'
        })
    
    def _log_request(self, method: str, url: str, **kwargs) -> None:
        """Log request details."""
        logger.info(f"Request: {method} {url}")
        if 'json' in kwargs:
            logger.debug(f"Request Body: {kwargs['json']}")
        if 'params' in kwargs:
            logger.debug(f"Request Params: {kwargs['params']}")
    
    def _log_response(self, response: requests.Response) -> None:
        """Log response details."""
        logger.info(f"Response Status: {response.status_code}")
        try:
            response_json = response.json()
            logger.debug(f"Response Body: {response_json}")
        except ValueError:
            logger.debug(f"Response Body: {response.text[:500]}")  # Limit text length
        except Exception as e:
            logger.warning(f"Could not log response body: {str(e)}")
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        **kwargs
    ) -> requests.Response:
        """
        Make an HTTP request and handle logging.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (e.g., '/users')
            **kwargs: Additional arguments to pass to requests
            
        Returns:
            Response object
            
        Raises:
            requests.RequestException: If request fails
        """
        url = f"{self.base_url}{endpoint}"
        self._log_request(method, url, **kwargs)
        
        try:
            # Add timeout to prevent hanging requests
            if 'timeout' not in kwargs:
                kwargs['timeout'] = 30
            
            response = self.session.request(method, url, **kwargs)
            self._log_response(response)
            
            # Log error responses with more detail
            if response.status_code >= 400:
                logger.warning(f"Error response {response.status_code} for {method} {url}")
                try:
                    error_body = response.json()
                    logger.warning(f"Error details: {error_body}")
                except ValueError:
                    logger.warning(f"Error response text: {response.text[:200]}")
            
            return response
        except requests.Timeout as e:
            logger.error(f"Request timeout: {method} {url}")
            logger.error(f"Error: {str(e)}")
            raise
        except requests.ConnectionError as e:
            logger.error(f"Connection error: {method} {url}")
            logger.error(f"Error: {str(e)}")
            raise
        except requests.RequestException as e:
            logger.error(f"Request failed: {method} {url}")
            logger.error(f"Error: {str(e)}")
            raise
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """
        Make a GET request.
        
        Args:
            endpoint: API endpoint
            params: Query parameters
            
        Returns:
            Response object
        """
        return self._make_request('GET', endpoint, params=params)
    
    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """
        Make a POST request.
        
        Args:
            endpoint: API endpoint
            json: JSON payload
            
        Returns:
            Response object
        """
        return self._make_request('POST', endpoint, json=json)
    
    def put(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """
        Make a PUT request.
        
        Args:
            endpoint: API endpoint
            json: JSON payload
            
        Returns:
            Response object
        """
        return self._make_request('PUT', endpoint, json=json)
    
    def delete(self, endpoint: str) -> requests.Response:
        """
        Make a DELETE request.
        
        Args:
            endpoint: API endpoint
            
        Returns:
            Response object
        """
        return self._make_request('DELETE', endpoint)
    
    def patch(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        """
        Make a PATCH request.
        
        Args:
            endpoint: API endpoint
            json: JSON payload
            
        Returns:
            Response object
        """
        return self._make_request('PATCH', endpoint, json=json)

