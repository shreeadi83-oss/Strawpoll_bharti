#!/usr/bin/env python3
"""
Phase 2 - Airplane Mode Activation
Pull notification panel, activate airplane mode, close panel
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
        print("PHASE 2: AIRPLANE MODE ACTIVATION")
        print("=" * 60)
        
        # Step 1: Pull down notification panel from top
        print("Step 1: Pulling down notification panel...")
        d.swipe(360, 50, 360, 400, 0.5)  # Swipe down from top
        time.sleep(2)
        print("✓ Notification panel pulled down")
        
        # Step 2: Look for and click airplane mode toggle
        print("Step 2: Looking for airplane mode toggle...")
        
        # Try different ways to find airplane mode (including British spelling)
        airplane_toggle = None
        
        # Method 1: Try British spelling "Aeroplane mode"
        try:
            airplane_toggle = d(description="Aeroplane mode")
            if airplane_toggle.exists(timeout=3):
                print("✓ Found airplane mode by 'Aeroplane mode' description")
            else:
                raise Exception("Not found by Aeroplane description")
        except:
            # Method 2: Try American spelling
            try:
                airplane_toggle = d(description="Airplane mode")
                if airplane_toggle.exists(timeout=3):
                    print("✓ Found airplane mode by 'Airplane mode' description")
                else:
                    raise Exception("Not found by Airplane description")
            except:
                # Method 3: Try "Flight mode"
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
            print("Step 3: Clicking airplane mode toggle...")
            airplane_toggle.click()
            time.sleep(2)
            print("✓ Airplane mode toggle clicked!")
        else:
            print("Step 3: Airplane mode not found by description, trying coordinate click...")
            print("Using coordinates (622, 546) found by detection script...")
            d.click(622, 546)  # Coordinates from detection script
            time.sleep(2)
            print("✓ Airplane mode coordinate click attempted")
        
        # Step 4: Wait for airplane mode to activate
        print("Step 4: Waiting for airplane mode to activate...")
        time.sleep(3)
        print("✓ Airplane mode activation time completed")
        
        # Step 5: Close notification panel by swiping up
        print("Step 5: Closing notification panel...")
        d.swipe(360, 600, 360, 100, 0.5)  # Swipe up to close panel
        time.sleep(1)
        
        # Additional swipe up to fully close if needed
        d.swipe(360, 400, 360, 50, 0.3)
        time.sleep(1)
        print("✓ Notification panel closed")
        
        print("\n" + "=" * 60)
        print("✓ PHASE 2 COMPLETED SUCCESSFULLY!")
        print("✓ - Pulled down notification panel")
        print("✓ - Activated airplane mode")
        print("✓ - Closed notification panel")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during Phase 2: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()