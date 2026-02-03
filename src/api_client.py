"""
API Client for Restful Booker API
Provides a reusable wrapper for HTTP operations
"""
import requests
from typing import Dict, Any, Optional
import config
from logger_config import get_logger

logger = get_logger(__name__)


class RestfulBookerClient:
    """Client for interacting with the Restful Booker API"""
    
    def __init__(self, base_url: str = None, timeout: int = None):
        """
        Initialize the API client
        
        Args:
            base_url: Base URL for the API (defaults to config.BASE_URL)
            timeout: Request timeout in seconds (defaults to config.REQUEST_TIMEOUT)
        """
        self.base_url = base_url or config.BASE_URL
        self.timeout = timeout or config.REQUEST_TIMEOUT
        logger.info(f"Initialized API client with base URL: {self.base_url}, timeout: {self.timeout}s")
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint"""
        endpoint = endpoint.lstrip('/')
        return f"{self.base_url}/{endpoint}"
    
    def get(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Perform GET request
        
        Args:
            endpoint: API endpoint (e.g., '/booking/1')
            headers: Optional headers to include
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        logger.info(f"GET request: {url}")
        if headers:
            logger.debug(f"GET headers: {headers}")
        try:
            response = requests.get(url, headers=headers, timeout=self.timeout)
            logger.info(f"GET response: Status {response.status_code} for {url}")
            try:
                response_json = response.json()
                logger.info(f"GET response body: {response_json}")
            except ValueError:
                logger.info(f"GET response body (text): {response.text}")
            logger.debug(f"GET response headers: {dict(response.headers)}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"GET request failed for {url}: {str(e)}")
            raise
    
    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None, 
             headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Perform POST request
        
        Args:
            endpoint: API endpoint (e.g., '/booking')
            data: Request payload
            headers: Optional headers to include
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        logger.info(f"POST request: {url}")
        if data:
            logger.info(f"POST payload: {data}")
        if headers:
            logger.debug(f"POST headers: {headers}")
        try:
            response = requests.post(url, json=data, headers=headers, timeout=self.timeout)
            logger.info(f"POST response: Status {response.status_code} for {url}")
            try:
                response_json = response.json()
                logger.info(f"POST response body: {response_json}")
            except ValueError:
                logger.info(f"POST response body (text): {response.text}")
            logger.debug(f"POST response headers: {dict(response.headers)}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"POST request failed for {url}: {str(e)}")
            raise
    
    def put(self, endpoint: str, data: Optional[Dict[str, Any]] = None,
            headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Perform PUT request
        
        Args:
            endpoint: API endpoint (e.g., '/booking/1')
            data: Request payload
            headers: Optional headers to include
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        logger.info(f"PUT request: {url}")
        if data:
            logger.info(f"PUT payload: {data}")
        if headers:
            logger.debug(f"PUT headers: {headers}")
        try:
            response = requests.put(url, json=data, headers=headers, timeout=self.timeout)
            logger.info(f"PUT response: Status {response.status_code} for {url}")
            try:
                response_json = response.json()
                logger.info(f"PUT response body: {response_json}")
            except ValueError:
                logger.info(f"PUT response body (text): {response.text}")
            logger.debug(f"PUT response headers: {dict(response.headers)}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"PUT request failed for {url}: {str(e)}")
            raise
    
    def patch(self, endpoint: str, data: Optional[Dict[str, Any]] = None,
              headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Perform PATCH request
        
        Args:
            endpoint: API endpoint (e.g., '/booking/1')
            data: Request payload
            headers: Optional headers to include
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        logger.info(f"PATCH request: {url}")
        if data:
            logger.info(f"PATCH payload: {data}")
        if headers:
            logger.debug(f"PATCH headers: {headers}")
        try:
            response = requests.patch(url, json=data, headers=headers, timeout=self.timeout)
            logger.info(f"PATCH response: Status {response.status_code} for {url}")
            try:
                response_json = response.json()
                logger.info(f"PATCH response body: {response_json}")
            except ValueError:
                logger.info(f"PATCH response body (text): {response.text}")
            logger.debug(f"PATCH response headers: {dict(response.headers)}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"PATCH request failed for {url}: {str(e)}")
            raise
    
    def delete(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """
        Perform DELETE request
        
        Args:
            endpoint: API endpoint (e.g., '/booking/1')
            headers: Optional headers to include
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        logger.info(f"DELETE request: {url}")
        if headers:
            logger.debug(f"DELETE headers: {headers}")
        try:
            response = requests.delete(url, headers=headers, timeout=self.timeout)
            logger.info(f"DELETE response: Status {response.status_code} for {url}")
            try:
                response_json = response.json()
                logger.info(f"DELETE response body: {response_json}")
            except ValueError:
                if response.text:
                    logger.info(f"DELETE response body (text): {response.text}")
                else:
                    logger.info("DELETE response body: (empty)")
            logger.debug(f"DELETE response headers: {dict(response.headers)}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"DELETE request failed for {url}: {str(e)}")
            raise

