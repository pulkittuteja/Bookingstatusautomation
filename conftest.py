"""
Pytest configuration and fixtures
"""
import pytest
import config
from api_client import RestfulBookerClient
from logger_config import setup_logging, get_logger

# Setup logging at the start of test session
logger = setup_logging(log_level=config.LOG_LEVEL if hasattr(config, 'LOG_LEVEL') else 'INFO')
logger.info("=" * 80)
logger.info("Starting test session")
logger.info("=" * 80)


@pytest.fixture(scope="session")
def api_client():
    """
    Session-scoped fixture providing API client instance
    Created once per test session for efficiency
    """
    logger.info("Creating API client instance")
    return RestfulBookerClient()


@pytest.fixture(scope="session")
def auth_token(api_client):
    """
    Session-scoped fixture for authentication token
    Retrieves token once per test session and reuses it
    
    Returns:
        str: Authentication token
    """
    credentials = {
        "username": config.AUTH_USERNAME,
        "password": config.AUTH_PASSWORD
    }
    
    logger.info("Authenticating to get token")
    response = api_client.post("/auth", data=credentials)
    
    # Assert authentication was successful
    assert response.status_code == 200, (
        f"Authentication failed with status {response.status_code}. "
        f"Response: {response.text}"
    )
    
    token_data = response.json()
    assert "token" in token_data, (
        f"Token not found in response. Response: {token_data}"
    )
    
    logger.info("Authentication successful, token obtained")
    return token_data["token"]


@pytest.fixture(scope="session")
def auth_headers(auth_token):
    """
    Session-scoped fixture providing authentication headers
    Returns headers dict with token for authenticated requests
    """
    return {
        "Cookie": f"token={auth_token}"
    }

