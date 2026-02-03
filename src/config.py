"""
Configuration file for API automation tests
Contains base URLs and other configurable settings
"""

# API Base URLs
BASE_URL = "https://restful-booker.herokuapp.com"

# Alternative environments (for future use)
BASE_URL_STAGING = "https://restful-booker-staging.herokuapp.com"
BASE_URL_DEV = "https://restful-booker-dev.herokuapp.com"

# Request Settings
REQUEST_TIMEOUT = 30  # seconds

# Authentication Credentials
AUTH_USERNAME = "admin"
AUTH_PASSWORD = "password123"

# Test Data Defaults
DEFAULT_CHECKIN_DATE = "2024-01-01"
DEFAULT_CHECKOUT_DATE = "2024-01-05"

# Logging Settings
LOG_LEVEL = "INFO"  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL

