"""
Test client for Mun-Echarikkai API
Demonstrates API usage and performance testing.
"""
import requests
import time
import json
from typing import Dict, Any

# Configuration
API_KEY = "demo_key_12345"
BASE_URL = "http://localhost:8000"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


def test_health_check():
    """Test health check endpoint."""
    print("\n=== Testing Health Check ===")
    start = time.time()
    
    response = requests.get(f"{BASE_URL}/health")
    elapsed = time.time() - start
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print(f"Time: {elapsed*1000:.2f}ms")
    
    return response.status_code == 200


def test_quick_assessment():
    """Test quick assessment endpoint."""
    print("\n=== Testing Quick Assessment ===")
    start = time.time()
    
    payload = {
        "query": "I want to plant rice in 2 acres near Salem with irrigation",
        "language": "en"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/quick-assess",
        headers=headers,
        json=payload
    )
    elapsed = time.time() - start
    
    print(f"Status: {response.status_code}")
    data = response.json()
    
    if data.get("success"):
        print(f"Entities: {data['data']['entities']}")
        print(f"Risk Score: {data['data']['risk_score']}")
        print(f"Risk Categories: {data['data']['risk_categories']}")
        print(f"Processing Time: {data['metadata']['processing_time']}s")
    else:
        print(f"Error: {data.get('error')}")
    
    print(f"Total Time: {elapsed*1000:.2f}ms")
    
    return response.status_code == 200


def test_crop_knowledge():
    """Test crop knowledge endpoint."""
    print("\n=== Testing Crop Knowledge ===")
    
    crops = ["rice", "wheat", "quinoa"]  # quinoa will use AI
    
    for crop in crops:
        print(f"\nCrop: {crop}")
        start = time.time()
        
        response = requests.get(
            f"{BASE_URL}/api/v1/crop/{crop}?use_ai=true",
            headers=headers
        )
        elapsed = time.time() - start
        
        data = response.json()
        
        if data.get("success"):
            crop_data = data['data']
            print(f"  Available: {crop_data.get('available')}")
            print(f"  Source: {crop_data.get('source')}")
            print(f"  Season: {crop_data.get('season')}")
            print(f"  Demand: {crop_data.get('demand')}")
            print(f"  Processing Time: {data['metadata']['processing_time']}s")
        else:
            print(f"  Error: {data.get('error')}")
        
        print(f"  Total Time: {elapsed*1000:.2f}ms")


def test_weather():
    """Test weather endpoint."""
    print("\n=== Testing Weather ===")
    start = time.time()
    
    payload = {
        "latitude": 11.6643,
        "longitude": 78.1460
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/weather",
        headers=headers,
        json=payload
    )
    elapsed = time.time() - start
    
    data = response.json()
    
    if data.get("success"):
        weather = data['data']
        print(f"Temperature: {weather.get('temperature')}°C")
        print(f"Humidity: {weather.get('humidity')}%")
        print(f"Conditions: {weather.get('conditions')}")
        print(f"Processing Time: {data['metadata']['processing_time']}s")
    else:
        print(f"Error: {data.get('error')}")
    
    print(f"Total Time: {elapsed*1000:.2f}ms")
    
    return response.status_code == 200


def test_complete_assessment():
    """Test complete risk assessment endpoint."""
    print("\n=== Testing Complete Assessment ===")
    print("Note: This may take 2-5 seconds due to LLM call")
    start = time.time()
    
    payload = {
        "query": "I want to plant rice in 2 acres near Salem with irrigation. I have taken a loan for seeds.",
        "language": "en",
        "latitude": 11.6643,
        "longitude": 78.1460,
        "use_ai_crop": True
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/assess",
        headers=headers,
        json=payload
    )
    elapsed = time.time() - start
    
    print(f"Status: {response.status_code}")
    data = response.json()
    
    if data.get("success"):
        result = data['data']
        print(f"\nEntities: {result['entities']}")
        print(f"Risk Score: {result['risk_score']}/10")
        print(f"Confidence: {result['confidence']}")
        print(f"Risk Categories: {result['risk_categories']}")
        print(f"\nHigh Risks: {len(result['high_risks'])}")
        for i, risk in enumerate(result['high_risks'][:3], 1):
            print(f"  {i}. {risk}")
        print(f"\nMitigation Actions: {len(result['mitigation'])}")
        for i, action in enumerate(result['mitigation'][:3], 1):
            print(f"  {i}. {action}")
        print(f"\nProcessing Time: {data['metadata']['processing_time']}s")
    else:
        print(f"Error: {data.get('error')}")
    
    print(f"Total Time: {elapsed:.2f}s")
    
    return response.status_code == 200


def test_authentication():
    """Test authentication and rate limiting."""
    print("\n=== Testing Authentication ===")
    
    # Test invalid API key
    print("\n1. Testing invalid API key...")
    invalid_headers = {
        "Authorization": "Bearer invalid_key",
        "Content-Type": "application/json"
    }
    
    response = requests.get(
        f"{BASE_URL}/api/v1/crop/rice",
        headers=invalid_headers
    )
    
    print(f"Status: {response.status_code}")
    print(f"Expected: 401 Unauthorized")
    print(f"Result: {'✓ PASS' if response.status_code == 401 else '✗ FAIL'}")
    
    # Test rate limiting (make multiple requests)
    print("\n2. Testing rate limiting...")
    print("Making 5 quick requests...")
    
    for i in range(5):
        response = requests.get(
            f"{BASE_URL}/api/v1/crop/rice",
            headers=headers
        )
        print(f"  Request {i+1}: {response.status_code}")
        time.sleep(0.1)
    
    print("Rate limit test complete (100 requests/hour limit)")


def performance_benchmark():
    """Run performance benchmark."""
    print("\n=== Performance Benchmark ===")
    
    tests = [
        ("Health Check", lambda: requests.get(f"{BASE_URL}/health")),
        ("Crop Knowledge (cached)", lambda: requests.get(f"{BASE_URL}/api/v1/crop/rice", headers=headers)),
        ("Quick Assessment", lambda: requests.post(
            f"{BASE_URL}/api/v1/quick-assess",
            headers=headers,
            json={"query": "rice cultivation", "language": "en"}
        ))
    ]
    
    for name, test_func in tests:
        times = []
        print(f"\n{name}:")
        
        # Warm-up
        test_func()
        
        # Run 10 times
        for _ in range(10):
            start = time.time()
            test_func()
            elapsed = (time.time() - start) * 1000
            times.append(elapsed)
        
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f"  Average: {avg_time:.2f}ms")
        print(f"  Min: {min_time:.2f}ms")
        print(f"  Max: {max_time:.2f}ms")


def main():
    """Run all tests."""
    print("=" * 60)
    print("Mun-Echarikkai API Test Suite")
    print("=" * 60)
    
    try:
        # Basic tests
        test_health_check()
        test_quick_assessment()
        test_crop_knowledge()
        test_weather()
        
        # Authentication tests
        test_authentication()
        
        # Performance benchmark
        performance_benchmark()
        
        # Complete assessment (slow, optional)
        print("\n" + "=" * 60)
        response = input("\nRun complete assessment test? (takes 2-5s) [y/N]: ")
        if response.lower() == 'y':
            test_complete_assessment()
        
        print("\n" + "=" * 60)
        print("All tests completed!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to API")
        print("Make sure the API is running: python api.py")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")


if __name__ == "__main__":
    main()
