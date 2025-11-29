"""
Test script for the Risk Assessment API
"""

import requests
import json


def test_single_assessment():
    """Test single session risk assessment"""
    url = "http://localhost:5001/api/risk-assessment"
    
    # High risk scenario
    high_risk_session = {
        "session_id": "test_session_001",
        "cart_value": 250.50,
        "cart_items": 3,
        "session_duration": 180,
        "browse_count": 8,
        "add_to_cart_count": 3,
        "view_cart_count": 2,
        "avg_time_between_events": 15.5,
        "delivery_fee": 12.99
    }
    
    print("Testing high-risk session...")
    response = requests.post(url, json=high_risk_session)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Low risk scenario
    low_risk_session = {
        "session_id": "test_session_002",
        "cart_value": 45.99,
        "cart_items": 1,
        "session_duration": 120,
        "browse_count": 3,
        "add_to_cart_count": 1,
        "view_cart_count": 1,
        "avg_time_between_events": 20.0,
        "delivery_fee": 5.99
    }
    
    print("Testing low-risk session...")
    response = requests.post(url, json=low_risk_session)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")


def test_batch_assessment():
    """Test batch risk assessment"""
    url = "http://localhost:5001/api/batch-assessment"
    
    sessions = {
        "sessions": [
            {
                "session_id": "batch_001",
                "cart_value": 150.00,
                "cart_items": 2,
                "session_duration": 200,
                "browse_count": 5,
                "add_to_cart_count": 2,
                "view_cart_count": 1,
                "avg_time_between_events": 25.0,
                "delivery_fee": 8.99
            },
            {
                "session_id": "batch_002",
                "cart_value": 89.99,
                "cart_items": 1,
                "session_duration": 90,
                "browse_count": 4,
                "add_to_cart_count": 1,
                "view_cart_count": 1,
                "avg_time_between_events": 15.0,
                "delivery_fee": 0
            }
        ]
    }
    
    print("Testing batch assessment...")
    response = requests.post(url, json=sessions)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")


def test_health():
    """Test health endpoint"""
    url = "http://localhost:5001/api/health"
    
    print("Testing health endpoint...")
    response = requests.get(url)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")


if __name__ == "__main__":
    print("=== Risk Assessment API Tests ===\n")
    
    try:
        test_health()
        test_single_assessment()
        test_batch_assessment()
        print("All tests completed!")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure the server is running.")
        print("Start the server with: python risk_api.py")
