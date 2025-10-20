#!/usr/bin/env python3
"""
Phase 3 - Restore and Close
Close the tab and turn off airplane mode
"""

import uiautomator2 as u2
import time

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
        print("PHASE 3: RESTORE AND CLOSE")
        print("=" * 60)
        
        # Step 1: Close the current tab
        print("Step 1: Closing current tab...")
        
        # Look for close button on the tab
        close_button = d(description="Close उमरेड नगरपरिषदेच्या नागराध्यक्ष पदासाठी भाजप आणि काँग्रेस पक्ष कोणत्या संभाव्य उमेदवारास त... - StrawPoll tab")
        if not close_button.exists(timeout=3):
            # Try generic close button description
            close_button = d(descriptionContains="Close")
        if not close_button.exists(timeout=3):
            # Try coordinate click for close button (X)
            print("Close button not found by description, trying coordinate click...")
            d.click(304, 344)  # Approximate close button position from debug output
            time.sleep(1)
            print("✓ Tab close attempted by coordinates")
        else:
            close_button.click()
            time.sleep(1)
            print("✓ Tab closed successfully")
        
        # Step 2: Pull down notification panel
        print("Step 2: Pulling down notification panel...")
        d.swipe(360, 50, 360, 400, 0.5)  # Swipe down from top
        time.sleep(2)
        print("✓ Notification panel pulled down")
        
        # Step 3: Find and click airplane mode to turn it OFF
        print("Step 3: Looking for airplane mode to turn OFF...")
        
        # Try to find airplane mode by description (British spelling)
        airplane_toggle = None
        try:
            airplane_toggle = d(description="Aeroplane mode")
            if airplane_toggle.exists(timeout=3):
                print("✓ Found airplane mode by 'Aeroplane mode' description")
            else:
                raise Exception("Not found by Aeroplane description")
        except:
            # Try American spelling
            try:
                airplane_toggle = d(description="Airplane mode")
                if airplane_toggle.exists(timeout=3):
                    print("✓ Found airplane mode by 'Airplane mode' description")
                else:
                    raise Exception("Not found by Airplane description")
            except:
                # Try Flight mode
                try:
                    airplane_toggle = d(description="Flight mode")
                    if airplane_toggle.exists(timeout=3):
                        print("✓ Found airplane mode by 'Flight mode' description")
                    else:
                        raise Exception("Not found by Flight description")
                except:
                    print("? Airplane mode toggle not found by description")
                    airplane_toggle = None
        
        if airplane_toggle and airplane_toggle.exists():
            print("Step 4: Clicking airplane mode to turn OFF...")
            airplane_toggle.click()
            time.sleep(2)
            print("✓ Airplane mode turned OFF!")
        else:
            print("Step 4: Using coordinate click to turn OFF airplane mode...")
            print("Using coordinates (622, 546) from previous detection...")
            d.click(622, 546)  # Coordinates from earlier detection
            time.sleep(2)
            print("✓ Airplane mode coordinate click attempted")
        
        # Step 5: Wait for airplane mode to deactivate
        print("Step 5: Waiting for airplane mode to deactivate...")
        time.sleep(3)
        print("✓ Airplane mode deactivation time completed")
        
        # Step 6: Close notification panel
        print("Step 6: Closing notification panel...")
        d.swipe(360, 600, 360, 100, 0.5)  # Swipe up to close panel
        time.sleep(1)
        
        # Additional swipe up to fully close if needed
        d.swipe(360, 400, 360, 50, 0.3)
        time.sleep(1)
        print("✓ Notification panel closed")
        
        print("\n" + "=" * 60)
        print("✓ PHASE 3 COMPLETED SUCCESSFULLY!")
        print("✓ - Closed the tab")
        print("✓ - Turned OFF airplane mode")
        print("✓ - Closed notification panel")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during Phase 3: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()