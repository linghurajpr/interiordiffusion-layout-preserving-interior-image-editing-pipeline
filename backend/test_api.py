"""
Simple test script to verify the InteriorDiffusion API is working
"""

import requests
import sys

def test_health_endpoint():
    """Test the health check endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Health check passed!")
            print(f"  Status: {data.get('status')}")
            print(f"  Device: {data.get('device')}")
            print(f"  Model loaded: {data.get('model_loaded')}")
            return True
        else:
            print(f"✗ Health check failed with status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to the backend server.")
        print("  Make sure the backend is running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_root_endpoint():
    """Test the root endpoint"""
    print("\nTesting root endpoint...")
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Root endpoint responded!")
            print(f"  Message: {data.get('message')}")
            print(f"  Status: {data.get('status')}")
            return True
        else:
            print(f"✗ Root endpoint failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def main():
    print("=" * 60)
    print("InteriorDiffusion Backend API Test")
    print("=" * 60)
    print()

    results = []
    results.append(test_health_endpoint())
    results.append(test_root_endpoint())

    print("\n" + "=" * 60)
    if all(results):
        print("All tests passed! The backend is ready to use.")
        print("\nYou can now:")
        print("1. Start the frontend: npm run dev")
        print("2. Open http://localhost:3000 in your browser")
        print("3. Upload an image and generate designs!")
        sys.exit(0)
    else:
        print("Some tests failed. Please check the backend server.")
        print("\nMake sure to:")
        print("1. Navigate to the backend folder: cd backend")
        print("2. Start the server: python main.py")
        sys.exit(1)

if __name__ == "__main__":
    main()
