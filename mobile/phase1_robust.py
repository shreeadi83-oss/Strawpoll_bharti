#!/usr/bin/env python3
"""
Phase 1 Robust - StrawPoll Voting with proper validation
"""

import uiautomator2 as u2
import time

def wait_and_check_bharti(d):
    """Wait and check if Bharti option is visible"""
    for attempt in range(3):
        bharti = d(resourceId="option-LVyK40RG6n0")
        if bharti.exists():
            return bharti
        time.sleep(1)
    return None

def wait_and_check_vote_button(d):
    """Wait and check if Vote button is visible"""
    for attempt in range(3):
        vote_btn = d(text="Vote")
        if vote_btn.exists():
            return vote_btn
        vote_btn = d(textContains="Vote")
        if vote_btn.exists():
            return vote_btn
        time.sleep(1)
    return None

def main():
    print("Connecting to phone...")
    d = u2.connect()
    
    if d.info:
        print(f"Connected to device: {d.info['productName']}")
    else:
        print("Failed to connect to device")
        return
    
    try:
        print("=" * 60)
        print("PHASE 1: STRAWPOLL VOTING WORKFLOW")
        print("=" * 60)
        
        # Open Chrome
        print("Opening Chrome...")
        d.app_start("com.android.chrome")
        time.sleep(3)
        
        # Navigate to poll
        print("Navigating to poll...")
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
        else:
            print("✗ Could not find address bar")
            return
        
        # First scroll to find Bharti
        print("Scrolling to find Bharti option...")
        d.swipe(360, 1400, 360, 100, 1.8)
        time.sleep(3)
        
        bharti = wait_and_check_bharti(d)
        if bharti:
            print("✓ Found Bharti option!")
            bharti.click()
            time.sleep(1)
            
            # Verify selection (check if radio button is now selected/checked)
            if bharti.info.get('checked', False) or bharti.info.get('selected', False):
                print("✓ Bharti option selected successfully!")
            else:
                print("? Bharti clicked but selection state unclear")
        else:
            print("✗ Could not find Bharti option after scroll")
            return
        
        # Now scroll to find Vote button - try incremental scrolling
        print("Scrolling to find Vote button...")
        
        # Try smaller scroll first
        d.swipe(360, 1300, 360, 300, 1.5)
        time.sleep(2)
        
        vote_button = wait_and_check_vote_button(d)
        
        if not vote_button:
            print("Vote button not found, trying more scroll...")
            d.swipe(360, 1300, 360, 200, 1.0)
            time.sleep(2)
            vote_button = wait_and_check_vote_button(d)
        
        if not vote_button:
            print("Still not found, trying final scroll...")
            d.swipe(360, 1200, 360, 400, 1.0)
            time.sleep(2)
            vote_button = wait_and_check_vote_button(d)
        
        if vote_button:
            print("✓ Found Vote button!")
            vote_button.click()
            time.sleep(2)
            print("✓ Vote button clicked!")
            
            # Check for success indicators (popup, page change, etc.)
            time.sleep(3)
            if d(textContains="Thank").exists() or d(textContains="voted").exists():
                print("✓ Vote appears to be successful!")
            else:
                print("? Vote clicked but no clear success indicator")
        else:
            print("✗ Could not find Vote button")
            print("DEBUG: Checking what's currently visible...")
            # Show current elements for debugging
            clickable = d(clickable=True)
            for i, element in enumerate(clickable[:5]):
                try:
                    text = element.get_text()
                    if text:
                        print(f"  Visible: '{text}'")
                except:
                    pass
            return
        
        # Wait for processing
        print("Waiting 7 seconds for popup and vote processing...")
        time.sleep(7)
        
        # Scroll up to access tab controls
        print("Scrolling up to access tab controls...")
        d.swipe(360, 800, 360, 1100, 0.5)
        time.sleep(2)
        
        # Open tab switcher
        print("Opening tab switcher...")
        tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button")
        if tab_switcher.exists():
            tab_switcher.click()
            time.sleep(1)
            print("✓ Tab switcher opened!")
        else:
            print("Tab switcher not found, trying coordinate click...")
            d.click(680, 50)
            time.sleep(1)
            print("? Attempted to open tab switcher")
        
        print("\n" + "=" * 60)
        print("✓ PHASE 1 COMPLETED!")
        print("✓ - Voted for Bharti")
        print("✓ - Opened tab switcher")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during Phase 1: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()