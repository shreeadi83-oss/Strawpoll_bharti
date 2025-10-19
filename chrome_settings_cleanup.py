#!/usr/bin/env python3
"""
Chrome Settings Data Cleanup Script
Navigates Chrome settings to clear stored site data
"""

import uiautomator2 as u2
import time

def main():
    # Connect to the emulator
    print("Connecting to Android emulator...")
    d = u2.connect()
    
    if not d.info:
        print("Failed to connect to device")
        return
    
    try:
        print("Starting Chrome settings data cleanup workflow...")
        
        # Step 1: Click the 3 vertical dots menu at top right
        print("Step 1: Opening Chrome menu (3 dots)...")
        menu_btn = d(resourceId="com.android.chrome:id/menu_button") or d(description="More options") or d(description="Open main menu")
        if menu_btn.exists(timeout=5):
            menu_btn.click()
            time.sleep(2)
            print("✓ Chrome menu opened")
        else:
            print("✗ Could not find Chrome menu button")
            return
        
        # Step 2: Select "Settings" from dropdown menu
        print("Step 2: Selecting Settings from menu...")
        settings_option = d(text="Settings") or d(textContains="Settings")
        if settings_option.exists(timeout=3):
            settings_option.click()
            time.sleep(3)
            print("✓ Settings opened")
        else:
            print("✗ Could not find Settings option in menu")
            return
        
        # Step 3: Scroll down once for 3000 pixels and select "Site Settings"
        print("Step 3: Scrolling down 3000 pixels to find Site Settings...")
        # Single scroll down 3000 pixels
        d.swipe(720, 3000, 720, 0, 1.0)  # Scroll down 3000 pixels
        time.sleep(2)
        
        site_settings = d(text="Site settings") or d(textContains="Site settings")
        if site_settings.exists(timeout=3):
            print("Found Site Settings, clicking...")
            site_settings.click()
            time.sleep(3)
            print("✓ Site Settings opened")
        else:
            print("✗ Could not find Site Settings option after 3000px scroll")
            return
        
        # Step 4: Three fast scrolls to find Data Stored
        print("Step 4: Three fast scrolls to find Data Stored...")
        # Three fast scrolls down to reach Data Stored
        d.swipe(720, 2500, 720, 100, 0.5)
        d.swipe(720, 2500, 720, 100, 0.5)  
        d.swipe(720, 2500, 720, 100, 0.5)
        time.sleep(2)
        
        # Look specifically for "Data Stored" or similar options
        data_stored = (d(text="Data stored") or 
                      d(textContains="Data stored") or
                      d(text="On-device site data") or
                      d(textContains="On-device site data") or
                      d(text="Storage") or 
                      d(textContains="Storage") or
                      d(text="Site data") or
                      d(textContains="Site data"))
        
        if data_stored.exists(timeout=3):
            print(f"Found Data Stored option with text: '{data_stored.info.get('text', 'N/A')}', clicking...")
            data_stored.click()
            time.sleep(3)
            print("✓ Data Stored page opened")
        else:
            print("✗ Could not find Data Stored option after 7000px scroll")
            print("Available options on screen:")
            # Debug: show what text elements are available
            try:
                all_text = d(className="android.widget.TextView")
                if all_text.exists():
                    for i in range(min(10, all_text.count)):
                        try:
                            text_elem = all_text[i]
                            text_content = text_elem.info.get('text', '')
                            if text_content:
                                print(f"  - {text_content}")
                        except:
                            continue
            except:
                pass
            return
        
        # Step 5: Find and click "Delete all data" button at bottom
        print("Step 5: Looking for Delete all data button...")
        # Scroll to bottom to find the delete button
        for _ in range(3):
            delete_btn = d(text="Delete all data") or d(textContains="Delete all") or d(text="Clear all") or d(textContains="Clear all")
            if delete_btn.exists(timeout=2):
                print("Found Delete all data button, clicking...")
                delete_btn.click()
                time.sleep(2)
                
                # Look for confirmation dialog and confirm
                confirm_btn = d(text="Delete") or d(text="Confirm") or d(text="OK") or d(text="Yes")
                if confirm_btn.exists(timeout=3):
                    confirm_btn.click()
                    time.sleep(2)
                    print("✓ Data deletion confirmed")
                else:
                    print("✓ Delete all data button clicked (no confirmation needed)")
                break
            else:
                # Scroll down to find the button
                d.swipe(720, 1500, 720, 800, 0.8)
                time.sleep(1)
        else:
            print("✗ Could not find Delete all data button")
            return
        
        # Step 6: Navigate back to tabs screen
        print("Step 6: Navigating back to tabs screen...")
        
        # Go back through the settings screens
        print("Going back from Data Stored to Site Settings...")
        d.press("back")
        time.sleep(1)
        
        print("Going back from Site Settings to main Settings...")
        d.press("back")
        time.sleep(1)
        
        print("Going back from Settings to Chrome...")
        d.press("back")
        time.sleep(1)
        
        # Now try to get to tabs screen
        print("Opening tabs screen...")
        # Look for tab switcher button
        tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button") or d(description="Tab switcher")
        if tab_switcher.exists(timeout=3):
            tab_switcher.click()
            time.sleep(2)
            print("✓ Successfully navigated back to tabs screen")
        else:
            print("Tab switcher not found, may already be on tabs screen")
        
        print("✓ Chrome settings data cleanup completed successfully!")
        print("Workflow summary:")
        print("  - Opened Chrome menu (3 dots)")
        print("  - Navigated to Settings")
        print("  - Found and opened Site Settings") 
        print("  - Found and opened Data Stored")
        print("  - Clicked Delete all data")
        print("  - Navigated back to tabs screen")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Make sure Chrome is open and accessible")
    
    finally:
        print("Settings cleanup script completed")

if __name__ == "__main__":
    main()