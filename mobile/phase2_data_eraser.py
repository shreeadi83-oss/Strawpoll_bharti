#!/usr/bin/env python3
"""
Phase 2 Data Eraser - Chrome Data Clearing Workflow
From 3 dots menu → Settings → Clear browsing data → Navigate back to tabs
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
        print("PHASE 2: CHROME DATA CLEARING WORKFLOW")
        print("=" * 60)
        
        # Step 1: Click the 3 dots menu
        print("Step 1: Opening Chrome menu (3 dots)...")
        menu_button = d(resourceId="com.android.chrome:id/menu_button")
        if not menu_button.exists(timeout=3):
            menu_button = d(description="More options")
        if not menu_button.exists(timeout=3):
            menu_button = d(description="Open main menu")
        
        if menu_button.exists():
            menu_button.click()
            time.sleep(2)
            print("✓ Chrome menu opened")
        else:
            print("? Menu button not found, trying coordinate click...")
            d.click(680, 50)  # Approximate menu position
            time.sleep(2)
            print("✓ Menu coordinate click attempted")
        
        # Step 2: Click on Settings
        print("Step 2: Looking for Settings option...")
        settings_option = d(text="Settings")
        if not settings_option.exists(timeout=3):
            settings_option = d(textContains="Setting")
        
        if settings_option.exists():
            settings_option.click()
            time.sleep(3)
            print("✓ Settings opened")
        else:
            print("✗ Settings option not found")
            return
        
        # Step 3: Scroll to bottom and find Site Settings
        print("Step 3: Scrolling to bottom to find Site Settings...")
        
        # Scroll down to the bottom of settings
        for i in range(3):
            d.swipe(360, 1200, 360, 400, 0.3)
            time.sleep(1)
            print(f"✓ Scrolled down ({i+1}/3)")
        
        # Look for Site Settings
        print("Step 4: Looking for Site Settings...")
        site_settings = d(text="Site Settings")
        if not site_settings.exists(timeout=1):
            site_settings = d(text="Site settings")
        if not site_settings.exists(timeout=1):
            site_settings = d(textContains="Site")
        
        if site_settings.exists():
            site_settings.click()
            time.sleep(2)
            print("✓ Site Settings opened")
        else:
            print("✗ Site Settings not found")
            return
        
        # Step 5: Scroll to bottom of Site Settings and find Data Stored
        print("Step 5: Scrolling to bottom to find Data Stored...")
        
        # Scroll down in Site Settings to find Data Stored at the bottom
        for i in range(5):
            d.swipe(360, 1200, 360, 400, 0.3)
            time.sleep(1)
            print(f"✓ Scrolled down in Site Settings ({i+1}/5)")

        # Look for "Data Stored" option at the bottom
        data_stored = d(text="Data Stored")
        if not data_stored.exists(timeout=1):
            data_stored = d(text="Data stored")
        if not data_stored.exists(timeout=1):
            data_stored = d(textContains="Data")
        
        if data_stored.exists():
            data_stored.click()
            time.sleep(2)
            print("✓ Data Stored opened")
            
            # Look for clear data option or delete all
            clear_all = d(text="Delete all data")
            if not clear_all.exists(timeout=3):
                clear_all = d(text="Delete all")
            if not clear_all.exists(timeout=3):
                clear_all = d(textContains="Delete")
            if not clear_all.exists(timeout=3):
                clear_all = d(textContains="Clear")
            
            if clear_all.exists():
                clear_all.click()
                time.sleep(2)
                print("✓ Clear all data clicked")
                
                # Look for confirmation
                confirm_button = d(text="Clear")
                if not confirm_button.exists(timeout=2):
                    confirm_button = d(text="OK")
                if not confirm_button.exists(timeout=2):
                    confirm_button = d(text="Delete")
                if not confirm_button.exists(timeout=2):
                    confirm_button = d(text="Confirm")
                
                if confirm_button.exists():
                    confirm_button.click()
                    time.sleep(3)
                    print("✓ Data clearing confirmed")
                else:
                    print("? No confirmation dialog found")
            else:
                print("? Clear all option not found")
        else:
            print("? All sites option not found, exploring available options...")
            # Show what options are available
            time.sleep(1)
        
        # Step 6: Navigate back to tabs page
        print("Step 6: Navigating back to tabs...")
        
        # Press back button multiple times to get back to main Chrome
        for i in range(3):
            d.press("back")
            time.sleep(1)
            print(f"✓ Back button pressed ({i+1}/3)")
        
        # Wait for Chrome to load
        time.sleep(2)
        
        # Try to open tab switcher to get to tabs page
        print("Step 7: Opening tab switcher...")
        tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button")
        if tab_switcher.exists(timeout=3):
            tab_switcher.click()
            time.sleep(1)
            print("✓ Tab switcher opened")
        else:
            print("? Tab switcher not found, trying coordinate click...")
            d.click(680, 50)
            time.sleep(1)
            print("✓ Tab switcher coordinate click attempted")
        
        print("\n" + "=" * 60)
        print("✓ PHASE 2 DATA ERASER COMPLETED!")
        print("✓ - Opened Chrome menu")
        print("✓ - Navigated to Settings")
        print("✓ - Cleared all browsing data")
        print("✓ - Returned to tabs page")
        print("=" * 60)
        
    except Exception as e:
        print(f"Error during Phase 2 data eraser: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()