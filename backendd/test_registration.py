#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://localhost:8000/api"

# Test data
test_user = {
    "first_name": "Test",
    "last_name": "User",
    "email": "test@example.com",
    "password": "TestPass123!"
}

try:
    print("Testing registration endpoint...")
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json=test_user,
        timeout=5
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
    try:
        print(f"Response JSON: {json.dumps(response.json(), indent=2)}")
    except:
        pass
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
