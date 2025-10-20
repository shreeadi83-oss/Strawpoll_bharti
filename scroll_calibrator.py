#!/usr/bin/env python3
"""
Scroll Calibrator - Test different scroll distances to find Bharti option
"""

import uiautomator2 as u2
import time

def test_scroll_distances():
    d = u2.connect()
    print(f"Connected to: {d.info['productName']}")
    print(f"Screen size: {d.info['displayWidth']}x{d.info['displayHeight']}")
    
    # Open Chrome to poll page first
    print("Opening Chrome and navigating to poll...")
    d.app_start("com.android.chrome")
    time.sleep(3)
    
    address_bar = d(resourceId="com.android.chrome:id/url_bar")
    if not address_bar.exists(timeout=5):
        address_bar = d(className="android.widget.EditText")
    
    if address_bar.exists():
        address_bar.click()
        time.sleep(1)
        d.send_keys("https://strawpoll.com/NoZrzpeLDZ3", clear=True)
        d.press("enter")
        time.sleep(8)
        print("✓ Page loaded")
    
    # Test different scroll distances
    scroll_tests = [
        {"name": "Small scroll", "params": (360, 1200, 360, 300, 1.5)},
        {"name": "Medium scroll", "params": (360, 1400, 360, 200, 1.8)},
        {"name": "Large scroll", "params": (360, 1400, 360, 100, 2.0)},
        {"name": "Extra large scroll", "params": (360, 1500, 360, 50, 2.5)},
        {"name": "Double scroll", "params": None}  # Special case
    ]
    
    for i, test in enumerate(scroll_tests, 1):
        print(f"\n=== Test {i}: {test['name']} ===")
        input("Press Enter to try this scroll...")
        
        if test['name'] == "Double scroll":
            # Two moderate scrolls
            d.swipe(360, 1300, 360, 250, 1.5)
            time.sleep(1)
            d.swipe(360, 1300, 360, 250, 1.5)
        else:
            d.swipe(*test['params'])
        
        time.sleep(2)
        
        # Check if Bharti option is visible
        bharti = d(resourceId="option-LVyK40RG6n0")
        if bharti.exists():
            print(f"✅ SUCCESS! Bharti found with {test['name']}")
            print(f"Use these parameters: d.swipe{test['params']}")
            break
        else:
            print(f"❌ Bharti not found with {test['name']}")
            
        # Scroll back up to reset
        print("Scrolling back up to reset...")
        d.swipe(360, 300, 360, 1200, 1.0)
        time.sleep(2)
    
    print("\nCalibration complete!")

if __name__ == "__main__":
    test_scroll_distances()