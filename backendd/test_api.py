import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_auth():
    """Test authentication endpoints"""
    print("\n=== Testing Auth ===")
    
    # Register
    print("\n1. Testing Registration...")
    register_data = {
        "first_name": "Test",
        "last_name": "User",
        "email": "test@n2tech.com",
        "password": "TestPass123"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
    if response.status_code == 200:
        print("✓ Registration successful")
        data = response.json()
        token = data.get("access_token")
        print(f"  Token: {token[:20]}...")
        return token
    else:
        print(f"✗ Registration failed: {response.text}")
        return None

def test_products():
    """Test products endpoints"""
    print("\n=== Testing Products ===")
    
    # Get all products
    print("\n1. Getting all products...")
    response = requests.get(f"{BASE_URL}/products")
    if response.status_code == 200:
        products = response.json()
        print(f"✓ Found {len(products)} products")
        if products:
            print(f"  First product: {products[0].get('name')}")
    else:
        print(f"✗ Failed to get products: {response.text}")
    
    # Get products by category
    print("\n2. Getting products by category (gpu)...")
    response = requests.get(f"{BASE_URL}/products?category=gpu")
    if response.status_code == 200:
        products = response.json()
        print(f"✓ Found {len(products)} GPU products")
    else:
        print(f"✗ Failed: {response.text}")
    
    # Search products
    print("\n3. Searching products (rtx)...")
    response = requests.get(f"{BASE_URL}/products?search=rtx")
    if response.status_code == 200:
        products = response.json()
        print(f"✓ Found {len(products)} results for 'rtx'")
    else:
        print(f"✗ Failed: {response.text}")

def test_cart(token):
    """Test cart endpoints"""
    if not token:
        print("\n=== Cart Tests (Skipped - No Token) ===")
        return
    
    print("\n=== Testing Cart ===")
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get cart
    print("\n1. Getting cart...")
    response = requests.get(f"{BASE_URL}/cart", headers=headers)
    if response.status_code == 200:
        cart = response.json()
        print(f"✓ Cart retrieved: {len(cart.get('items', []))} items")
    else:
        print(f"✗ Failed: {response.text}")
    
    # Add to cart
    print("\n2. Adding product to cart...")
    add_data = {"product_id": 1, "quantity": 2}
    response = requests.post(f"{BASE_URL}/cart", json=add_data, headers=headers)
    if response.status_code == 200:
        print("✓ Product added to cart")
    else:
        print(f"✗ Failed: {response.text}")
    
    # Get cart again
    print("\n3. Getting updated cart...")
    response = requests.get(f"{BASE_URL}/cart", headers=headers)
    if response.status_code == 200:
        cart = response.json()
        print(f"✓ Cart now has {len(cart.get('items', []))} items")
    else:
        print(f"✗ Failed: {response.text}")

def main():
    print("\n" + "="*50)
    print("N2TECH SHOP API Test Suite")
    print("="*50)
    print("\nMake sure the backend is running on http://localhost:8000")
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL.replace('/api', '')}/health")
        if response.status_code != 200:
            print("\n✗ Server is not responding correctly")
            return
    except requests.exceptions.ConnectionError:
        print("\n✗ Cannot connect to server on http://localhost:8000")
        print("  Start the backend with: npm start")
        return
    
    print("✓ Server is running")
    
    # Run tests
    token = test_auth()
    test_products()
    test_cart(token)
    
    print("\n" + "="*50)
    print("Tests complete!")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
