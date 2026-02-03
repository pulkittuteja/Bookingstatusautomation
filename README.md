# Bookingstatusautomation

# Restful Booker API Automation Tests

This project contains automated API tests for the Restful Booker API using Python and Pytest.

## Project Structure

```
Project/
├── src/                   # Source code package
│   ├── __init__.py
│   ├── api_client.py      # API client wrapper
│   └── config.py          # Configuration file (base URLs, timeouts, etc.)
├── test_data/             # Test data folder
│   └── sample_booking.json # Sample booking data in JSON format
├── tests/                 # Test package
│   ├── __init__.py
│   └── test_bookings.py  # Test scenarios
├── conftest.py            # Pytest fixtures (authentication, etc.)
├── requirements.txt       # Python dependencies
├── pytest.ini            # Pytest configuration
├── logs/                  # Test execution logs (auto-generated)
└── README.md             # This file
```

This structure follows pytest best practices:
- **`src/`** - Contains all source code (API client, config) as a proper Python package
- **`test_data/`** - Contains sample test data separated from test logic
- **`tests/`** - Contains all test files as a separate package
- **`conftest.py`** - At root level, automatically discovered by pytest
- **`pytest.ini`** - Configures pytest to find tests and add `src/` to Python path

## Setup

1. **Install Python 3.8+** (if not already installed)
   - Check your Python version: `python3 --version` or `python --version`

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests Locally

### Basic Commands

**Run all tests:**
```bash
pytest
```

**Run with verbose output:**
```bash
pytest -v
```

**Run specific test file:**
```bash
pytest tests/test_bookings.py
```

**Run specific test:**
```bash
pytest tests/test_bookings.py::TestBookingOperations::test_create_booking
```

**Run tests in parallel (faster execution):**
```bash
pytest -n auto
```


## Test Reports

### HTML Report
Generate an HTML report:
```bash
pytest --html=report.html --self-contained-html
```

The report will be saved as `report.html` in the project root.

### JUnit XML Report
Generate a JUnit XML report:
```bash
pytest --junitxml=report.xml
```

The report will be saved as `report.xml` in the project root.

### Combined Reports
Generate both HTML and JUnit XML:
```bash
pytest --html=report.html --self-contained-html --junitxml=report.xml
```

## Test Scenarios

The test suite includes:

1. **Create Booking** - Creates a new booking and validates response
2. **Get Booking** - Retrieves a booking and verifies data
3. **Update Booking** - Updates booking details with authentication
4. **Delete Booking** - Deletes a booking and verifies deletion
5. **Negative Test Cases**:
   - Fetch non-existing booking
   - Update booking without authentication
   - Delete booking with invalid ID

6. **Data-Driven Tests** - Parameterized tests for creating bookings with different data

## Configuration

All configuration settings are stored in `src/config.py`, including:
- Base URLs (production, staging, dev)
- Request timeout settings
- Authentication credentials
- Default test data values

To change the base URL or other settings, edit `src/config.py`.

## Test Data

Sample test data is stored in the `test_data/` folder as JSON files:
- **`test_data/sample_booking.json`** - Contains sample booking data in JSON format

This JSON-based approach allows for:
- Easy maintenance of test data (no code changes needed)
- Direct readability and editing
- Reusability across multiple tests
- Better organization of test fixtures
- Easy addition of new test data types

The JSON file is automatically loaded by the `sample_booking_data` fixture in `conftest.py`. 
To add new test data, create a new JSON file in `test_data/` (e.g., `test_data/sample_user.json`).

## API Base URL

- Base URL: `https://restful-booker.herokuapp.com` (configured in `config.py`)
- Documentation: https://restful-booker.herokuapp.com/apidoc/index.html

## Logging

The project includes comprehensive logging to help with debugging and monitoring test execution.

### Log Files Location

Logs are automatically saved to the `logs/` directory in the project root:
```
Project/
└── logs/
    └── test_execution_YYYYMMDD_HHMMSS.log
```

Each test run creates a new log file with a timestamp, so you can track multiple test executions.

### Log Levels

- **INFO**: General information about test execution, API calls, and responses
- **DEBUG**: Detailed information including request payloads
- **ERROR**: Error messages when API calls fail

### Viewing Logs

**View the latest log file:**
```bash
ls -lt logs/ | head -1
tail -f logs/test_execution_*.log  # Follow the latest log file
```

**View logs in real-time while tests run:**
```bash
pytest -v -s  # -s flag shows print statements and logs to console
```

**Search logs for errors:**
```bash
grep -i error logs/test_execution_*.log
```

### Log Content

Logs include:
- Test session start/end
- API client initialization
- All HTTP requests (GET, POST, PUT, DELETE) with URLs
- HTTP response status codes
- Authentication events
- Error messages with full details

## Notes

- Authentication token is automatically retrieved once per test session using a Pytest fixture
- Tests are independent and can be run in any order
- All API calls use a 30-second timeout
- Assertions include meaningful error messages for better debugging
- Logs are automatically generated in the `logs/` directory for each test run

