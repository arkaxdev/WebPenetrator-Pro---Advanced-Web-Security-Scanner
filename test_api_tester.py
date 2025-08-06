"""
API Tester Test with Pars Premium Plugin Method
"""

from modules.api_tester import APITester
import json

def test_api_login():
    """Test API login similar to plugin"""
    tester = APITester()
    
    # Test URLs
    test_urls = [
        "https://api.divateam.co/api/v1/auth/signin",
        "https://example.com/api/login",
        "https://example.com/auth/signin"
    ]
    
    # Test credentials
    test_credentials = [
        ("admin", "admin123"),
        ("test", "test123"),
        ("user", "password")
    ]
    
    print("=== API Tester Test with Pars Premium Plugin Method ===\n")
    
    for url in test_urls:
        print(f"\n🔍 Testing URL: {url}")
        print("-" * 50)
        
        for username, password in test_credentials:
            print(f"\n📝 Testing with: {username} / {password}")
            
            result = tester.test_api_endpoint(url, username, password)
            
            if result['status'] == 'success':
                print(f"✅ Login successful!")
                
                # Display received information
                if result['response_data']['type'] == 'json':
                    data = result['response_data']['data']
                    
                    # Check token
                    if 'token' in result:
                        print(f"🔑 Token: {result['token'][:20]}...")
                    
                    # Check user
                    if 'user' in result:
                        print(f"👤 User: {json.dumps(result['user'], indent=2)}")
                    
                    # Display full data
                    print(f"\n📄 Response Data:")
                    print(json.dumps(data, indent=2, ensure_ascii=False)[:500])
                    
                # Check hashes
                if result['hash_analysis']:
                    print(f"\n🔐 Found hashes:")
                    for hash_info in result['hash_analysis']:
                        print(f"  - {hash_info['type']}: {hash_info['hash']}")
                
                # Cracked hashes
                if result['cracked_hashes']:
                    print(f"\n🔓 Cracked hashes:")
                    for crack in result['cracked_hashes']:
                        print(f"  - {crack['original_hash']} => {crack['cracked_password']}")
                        
            else:
                print(f"❌ Login failed")
                if result['error']:
                    print(f"   Error: {result['error']}")
    
    print("\n\n=== Brute Force Test ===")
    print("-" * 50)
    
    # Brute force test
    test_url = "https://api.example.com/login"
    test_username = "admin"
    
    print(f"\n🔨 Starting Brute Force for: {test_username} @ {test_url}")
    
    brute_result = tester.brute_force_api(test_url, test_username, 20)
    
    if brute_result['success']:
        print(f"✅ Password found: {brute_result['found_password']}")
        print(f"   Attempts: {brute_result['attempts']}")
    else:
        print(f"❌ Password not found")
        print(f"   Attempts: {brute_result['attempts']}")
    
    print("\n\n=== Hash Cracker Test ===")
    print("-" * 50)
    
    # Hash cracking test
    test_hashes = [
        "5d41402abc4b2a76b9719d911017c592",  # MD5 of "hello"
        "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d",  # SHA1 of "hello"
        "YWRtaW4=",  # Base64 of "admin"
        "cGFzc3dvcmQ="  # Base64 of "password"
    ]
    
    for hash_value in test_hashes:
        print(f"\n🔐 Testing hash: {hash_value}")
        
        crack_result = tester.advanced_hash_crack(hash_value)
        
        if crack_result['cracked']:
            print(f"✅ Hash cracked!")
            print(f"   Type: {crack_result['detected_type']}")
            print(f"   Password: {crack_result['password']}")
            print(f"   Method: {crack_result['method']}")
        else:
            print(f"❌ Hash not cracked")
            print(f"   Detected type: {crack_result['detected_type']}")

if __name__ == "__main__":
    test_api_login()
