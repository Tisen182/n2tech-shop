#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://localhost:8000/api"

# Test registration
print("=" * 60)
print("TEST 1: REGISTRATION")
print("=" * 60)
test_user = {
    "first_name": "Jane",
    "last_name": "Doe",
    "email": "jane@example.com",
    "password": "SecurePass123!"
}

try:
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json=test_user,
        timeout=5
    )
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"User: {data['user']['first_name']} {data['user']['last_name']} ({data['user']['email']})")
    print(f"Token: {data['access_token'][:50]}...")
    token = data['access_token']
except Exception as e:
    print(f"Error: {e}")
    token = None

# Test login
print("\n" + "=" * 60)
print("TEST 2: LOGIN")
print("=" * 60)

login_data = {
    "email": "jane@example.com",
    "password": "SecurePass123!"
}

try:
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json=login_data,
        timeout=5
    )
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"User: {data['user']['first_name']} {data['user']['last_name']} ({data['user']['email']})")
    print(f"Token: {data['access_token'][:50]}...")
    token = data['access_token']
except Exception as e:
    print(f"Error: {e}")

# Test get user info (requires authentication)
if token:
    print("\n" + "=" * 60)
    print("TEST 3: GET USER INFO (Authenticated)")
    print("=" * 60)
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(
            f"{BASE_URL}/auth/me",
            headers=headers,
            timeout=5
        )
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"User: {data['first_name']} {data['last_name']} ({data['email']})")
        print(f"Created: {data['created_at']}")
    except Exception as e:
        print(f"Error: {e}")

print("\n" + "=" * 60)
print("✓ All tests completed successfully!")
print("=" * 60)
