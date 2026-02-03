# Assertions and Error Handling Summary

## Error Handling

### API Client Level (api_client.py)
✅ **Implemented:**
- Try-except blocks for all HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Catches `requests.exceptions.RequestException` for network/HTTP errors
- Logs errors before re-raising them
- Handles JSON parsing errors (ValueError) when response is not JSON

### Test Level
✅ **Implemented:**
- Assertions with meaningful error messages
- Status code validation
- Response structure validation
- Field-level validation

## Assertions Used

### Status Code Assertions (11 types):
1. `assert response.status_code == 200` - Success responses
2. `assert response.status_code == 201` - Created (DELETE)
3. `assert response.status_code == 404` - Not Found
4. `assert response.status_code == 403` - Forbidden
5. `assert response.status_code in [404, 405]` - Multiple valid statuses

### Response Structure Assertions:
6. `assert "bookingid" in booking_response` - Key existence check
7. `assert "token" in token_data` - Token presence (in conftest)

### Field Value Assertions (Equality):
8. `assert booking["firstname"] == expected_value` - String comparison
9. `assert booking["lastname"] == expected_value` - String comparison
10. `assert booking["totalprice"] == expected_value` - Integer comparison
11. `assert booking["depositpaid"] == expected_value` - Boolean comparison
12. `assert booking["bookingdates"]["checkin"] == expected_value` - Nested dict comparison
13. `assert booking["bookingdates"]["checkout"] == expected_value` - Nested dict comparison

### Total: 33 assertions across 11 tests

