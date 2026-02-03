"""
Test suite for Restful Booker API
Tests cover CRUD operations and negative test cases
"""
import json
import pytest
from pathlib import Path
from api_client import RestfulBookerClient


def load_booking_data():
    json_path = Path(__file__).parent.parent / "test_data" / "sample_booking.json"
    with open(json_path, 'r') as f:
        return json.load(f)


class TestBookingOperations:
    """Test class for booking CRUD operations"""
    
    def test_create_booking(self, api_client):
        sample_booking_data = load_booking_data()
        response = api_client.post("/booking", data=sample_booking_data)
        
        assert response.status_code == 200, (
            f"Expected status 200, got {response.status_code}. "
            f"Response: {response.text}"
        )
        
        booking_response = response.json()
        assert "bookingid" in booking_response, (
            "Response missing 'bookingid' field. "
            f"Response: {booking_response}"
        )
        
        booking = booking_response["booking"]
        assert booking["firstname"] == sample_booking_data["firstname"], (
            f"Firstname mismatch. Expected: {sample_booking_data['firstname']}, "
            f"Got: {booking.get('firstname')}"
        )
        assert booking["lastname"] == sample_booking_data["lastname"], (
            f"Lastname mismatch. Expected: {sample_booking_data['lastname']}, "
            f"Got: {booking.get('lastname')}"
        )
        assert booking["totalprice"] == sample_booking_data["totalprice"], (
            f"Totalprice mismatch. Expected: {sample_booking_data['totalprice']}, "
            f"Got: {booking.get('totalprice')}"
        )
        assert booking["depositpaid"] == sample_booking_data["depositpaid"], (
            f"Depositpaid mismatch. Expected: {sample_booking_data['depositpaid']}, "
            f"Got: {booking.get('depositpaid')}"
        )
        assert booking["bookingdates"]["checkin"] == sample_booking_data["bookingdates"]["checkin"], (
            f"Checkin date mismatch. Expected: {sample_booking_data['bookingdates']['checkin']}, "
            f"Got: {booking.get('bookingdates', {}).get('checkin')}"
        )
        assert booking["bookingdates"]["checkout"] == sample_booking_data["bookingdates"]["checkout"], (
            f"Checkout date mismatch. Expected: {sample_booking_data['bookingdates']['checkout']}, "
            f"Got: {booking.get('bookingdates', {}).get('checkout')}"
        )
    
    def test_get_booking(self, api_client):
        sample_booking_data = load_booking_data()
        create_response = api_client.post("/booking", data=sample_booking_data)
        assert create_response.status_code == 200, (
            f"Failed to create booking. Status: {create_response.status_code}"
        )
        booking_id = create_response.json()["bookingid"]
        
        get_response = api_client.get(f"/booking/{booking_id}")
        assert get_response.status_code == 200, (
            f"Expected status 200 when getting booking {booking_id}, "
            f"got {get_response.status_code}. Response: {get_response.text}"
        )
        
        retrieved_booking = get_response.json()
        assert retrieved_booking["firstname"] == sample_booking_data["firstname"], (
            f"Firstname mismatch. Expected: {sample_booking_data['firstname']}, "
            f"Got: {retrieved_booking.get('firstname')}"
        )
        assert retrieved_booking["lastname"] == sample_booking_data["lastname"], (
            f"Lastname mismatch. Expected: {sample_booking_data['lastname']}, "
            f"Got: {retrieved_booking.get('lastname')}"
        )
        assert retrieved_booking["totalprice"] == sample_booking_data["totalprice"], (
            f"Totalprice mismatch. Expected: {sample_booking_data['totalprice']}, "
            f"Got: {retrieved_booking.get('totalprice')}"
        )
        assert retrieved_booking["bookingdates"]["checkin"] == sample_booking_data["bookingdates"]["checkin"], (
            f"Checkin date mismatch. Expected: {sample_booking_data['bookingdates']['checkin']}, "
            f"Got: {retrieved_booking.get('bookingdates', {}).get('checkin')}"
        )
    
    def test_update_booking(self, api_client, auth_headers):
        sample_booking_data = load_booking_data()
        create_response = api_client.post("/booking", data=sample_booking_data)
        assert create_response.status_code == 200, (
            f"Failed to create booking. Status: {create_response.status_code}"
        )
        booking_id = create_response.json()["bookingid"]
        
        update_data = sample_booking_data.copy()
        update_data["firstname"] = "Jane"
        update_data["totalprice"] = 300
        
        update_response = api_client.put(
            f"/booking/{booking_id}",
            data=update_data,
            headers=auth_headers
        )
        
        assert update_response.status_code == 200, (
            f"Expected status 200 when updating booking {booking_id}, "
            f"got {update_response.status_code}. Response: {update_response.text}"
        )
        
        updated_booking = update_response.json()
        assert updated_booking["firstname"] == "Jane", (
            f"Firstname not updated. Expected: 'Jane', "
            f"Got: {updated_booking.get('firstname')}"
        )
        assert updated_booking["totalprice"] == 300, (
            f"Totalprice not updated. Expected: 300, "
            f"Got: {updated_booking.get('totalprice')}"
        )
        
        get_response = api_client.get(f"/booking/{booking_id}")
        assert get_response.status_code == 200, (
            f"Failed to retrieve updated booking. Status: {get_response.status_code}"
        )
        retrieved_booking = get_response.json()
        assert retrieved_booking["firstname"] == "Jane", (
            "Firstname change not persisted. "
            f"Expected: 'Jane', Got: {retrieved_booking.get('firstname')}"
        )
        assert retrieved_booking["totalprice"] == 300, (
            "Totalprice change not persisted. "
            f"Expected: 300, Got: {retrieved_booking.get('totalprice')}"
        )
    
    def test_delete_booking(self, api_client, auth_headers):
        sample_booking_data = load_booking_data()
        create_response = api_client.post("/booking", data=sample_booking_data)
        assert create_response.status_code == 200, (
            f"Failed to create booking. Status: {create_response.status_code}"
        )
        booking_id = create_response.json()["bookingid"]
        
        delete_response = api_client.delete(
            f"/booking/{booking_id}",
            headers=auth_headers
        )
        
        assert delete_response.status_code == 201, (
            f"Expected status 201 when deleting booking {booking_id}, "
            f"got {delete_response.status_code}. Response: {delete_response.text}"
        )
        
        get_response = api_client.get(f"/booking/{booking_id}")
        assert get_response.status_code == 404, (
            f"Expected status 404 for deleted booking {booking_id}, "
            f"got {get_response.status_code}. Booking should not exist."
        )


class TestNegativeCases:
    """Test class for negative test scenarios"""
    
    def test_get_nonexistent_booking(self, api_client):
        non_existent_id = 999999
        
        response = api_client.get(f"/booking/{non_existent_id}")
        
        assert response.status_code == 404, (
            f"Expected status 404 for non-existent booking {non_existent_id}, "
            f"got {response.status_code}. Response: {response.text}"
        )
    
    def test_update_booking_without_auth(self, api_client):
        sample_booking_data = load_booking_data()
        create_response = api_client.post("/booking", data=sample_booking_data)
        assert create_response.status_code == 200, (
            f"Failed to create booking. Status: {create_response.status_code}"
        )
        booking_id = create_response.json()["bookingid"]
        
        update_data = sample_booking_data.copy()
        update_data["firstname"] = "Unauthorized"
        
        update_response = api_client.put(
            f"/booking/{booking_id}",
            data=update_data
        )
        
        assert update_response.status_code == 403, (
            f"Expected status 403 when updating without auth, "
            f"got {update_response.status_code}. Response: {update_response.text}"
        )
    
    def test_delete_booking_with_invalid_id(self, api_client, auth_headers):
        invalid_id = 999999
        
        delete_response = api_client.delete(
            f"/booking/{invalid_id}",
            headers=auth_headers
        )
        
        assert delete_response.status_code in [404, 405], (
            f"Expected status 404 or 405 for invalid booking ID {invalid_id}, "
            f"got {delete_response.status_code}. Response: {delete_response.text}"
        )


class TestDataDrivenBooking:
    """Test class for data-driven tests using parametrization"""
    
    @pytest.mark.parametrize("firstname,lastname,totalprice", [
        ("Alice", "Smith", 150),
        ("Bob", "Johnson", 250),
        ("Charlie", "Brown", 350),
        ("Diana", "Williams", 450),
    ])
    def test_create_booking_with_different_data(
        self, api_client, firstname, lastname, totalprice
    ):
        booking_data = {
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2024-02-01",
                "checkout": "2024-02-05"
            },
            "additionalneeds": "WiFi"
        }
        
        response = api_client.post("/booking", data=booking_data)
        
        assert response.status_code == 200, (
            f"Failed to create booking for {firstname} {lastname}. "
            f"Status: {response.status_code}, Response: {response.text}"
        )
        
        booking_response = response.json()
        assert "bookingid" in booking_response, (
            f"Response missing 'bookingid' for {firstname} {lastname}. "
            f"Response: {booking_response}"
        )
        
        booking = booking_response["booking"]
        assert booking["firstname"] == firstname, (
            f"Firstname mismatch for {firstname} {lastname}. "
            f"Expected: {firstname}, Got: {booking.get('firstname')}"
        )
        assert booking["lastname"] == lastname, (
            f"Lastname mismatch for {firstname} {lastname}. "
            f"Expected: {lastname}, Got: {booking.get('lastname')}"
        )
        assert booking["totalprice"] == totalprice, (
            f"Totalprice mismatch for {firstname} {lastname}. "
            f"Expected: {totalprice}, Got: {booking.get('totalprice')}"
        )

