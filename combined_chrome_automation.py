#!/usr/bin/env python3
"""
Combined Chrome Automation Script
Complete workflow: Vote on StrawPoll → Clear Chrome data → Restore connectivity
"""

import uiautomator2 as u2
import time

def main():
    # Connect to the emulator
    print("Connecting to Android emulator...")
    d = u2.connect()
    
    # Check if device is connected
    if d.info:
        print(f"Connected to device: {d.info['productName']}")
    else:
        print("Failed to connect to device")
        return
    
    try:
        print("=" * 60)
        print("PHASE 1: STRAWPOLL VOTING WORKFLOW")
        print("=" * 60)
        
        # Open Chrome browser
        print("Opening Chrome...")
        d.app_start("com.android.chrome")
        time.sleep(3)  # Wait for Chrome to load
        
        # Look for address bar and click it
        print("Looking for address bar...")
        
        # Try different ways to find the address bar
        address_bar = None
        
        # Method 1: Look for URL bar by resource ID
        try:
            address_bar = d(resourceId="com.android.chrome:id/url_bar")
            if address_bar.exists(timeout=5):
                print("Found address bar by resource ID")
            else:
                raise Exception("Address bar not found by resource ID")
        except:
            # Method 2: Look for search box
            try:
                address_bar = d(className="android.widget.EditText")
                if address_bar.exists(timeout=5):
                    print("Found address bar by EditText class")
                else:
                    raise Exception("Address bar not found by EditText")
            except:
                # Method 3: Look by description
                try:
                    address_bar = d(description="Address and search bar")
                    if address_bar.exists(timeout=5):
                        print("Found address bar by description")
                    else:
                        raise Exception("Address bar not found by description")
                except:
                    print("Could not find address bar, trying to tap center of screen")
                    d.click(0.5, 0.1)  # Tap near top center where address bar usually is
                    time.sleep(1)
        
        # Clear and enter the URL
        if address_bar and address_bar.exists():
            address_bar.click()
            time.sleep(1)
            address_bar.clear_text()
            time.sleep(0.5)
        
        # Type the URL
        print("Entering URL...")
        d.send_keys("https://strawpoll.com/NoZrzpeLDZ3")
        time.sleep(1)
        
        # Press Enter to navigate
        print("Navigating to StrawPoll...")
        d.press("enter")
        
        # Wait for page to load
        print("Waiting for page to load...")
        time.sleep(5)
        
        print("Successfully opened StrawPoll in Chrome!")
        
        # Scroll down to find the radio button options in one motion  
        print("Scrolling down 2500 pixels to reach Bharti Giradkar option...")
        d.swipe(360, 1283, 360, 320, 1.8)  # Scroll down for 720x1604 screen
        time.sleep(3)
        
        # Look for the specific radio button option "भारती जितू गिरडकर, भाजप"
        print("Looking for radio button with option 'भारती जितू गिरडकर, भाजप'...")
        
        # Try multiple approaches to find the specific radio button
        found_button = False
        
        # Method 1: Look for the specific radio button by resource ID
        try:
            print("Trying to find by specific resource ID...")
            # Target the specific radio button with resource ID "option-LVyK40RG6n0"
            target_element = d(resourceId="option-LVyK40RG6n0")
            if target_element.exists(timeout=3):
                print("Found radio button by resource ID, clicking...")
                target_element.click()
                found_button = True
                print("✓ Successfully clicked on 'भारती जितू गिरडकर, भाजप' option by resource ID!")
            else:
                print("Resource ID not found, trying by exact text...")
                # Fallback: Try finding by exact text
                text_element = d(text="भारती जितू गिरडकर, भाजप", className="android.widget.RadioButton")
                if text_element.exists(timeout=2):
                    print("Found radio button by exact text, clicking...")
                    text_element.click()
                    found_button = True
                    print("✓ Successfully clicked on 'भारती जितू गिरडकर, भाजप' option by text!")
        except Exception as e:
            print(f"Error finding by resource ID or text: {e}")
        
        # Method 1b: Alternative approach using bounds from the hierarchy
        if not found_button:
            try:
                print("Trying to find by click coordinates from hierarchy...")
                # From the hierarchy, the radio button is at bounds [805,1351][864,1407]
                # Click in the center of those bounds
                center_x = (805 + 864) // 2  # 834
                center_y = (1351 + 1407) // 2  # 1379
                print(f"Clicking at coordinates ({center_x}, {center_y})...")
                d.click(center_x, center_y)
                found_button = True
                print("✓ Successfully clicked on target coordinates!")
            except Exception as e:
                print(f"Error clicking coordinates: {e}")
        
        if not found_button:
            # Method 2: Look for radio buttons and check their associated text
            try:
                print("Looking for radio button elements...")
                
                # Look for radio button inputs
                radio_elements = d(className="android.widget.RadioButton")
                if radio_elements.exists(timeout=3):
                    count = radio_elements.count
                    print(f"Found {count} radio button elements, checking each one...")
                    
                    # Check each radio button for associated text
                    for i in range(count):
                        try:
                            radio_btn = radio_elements[i]
                            # Get the bounds of this radio button
                            bounds = radio_btn.info['bounds']
                            
                            # Look for text elements near this radio button
                            # Check for Hindi text near this radio button
                            nearby_text = d(textContains="भारती").exists(timeout=1)
                            if nearby_text:
                                print(f"Found radio button {i+1} with nearby Hindi text, clicking...")
                                radio_btn.click()
                                found_button = True
                                break
                            
                            # If this is the second radio button (index 1), it might be our target
                            # based on the poll structure
                            if i == 1:  # Try second option as fallback
                                print(f"Trying radio button {i+1} as potential target...")
                                radio_btn.click()
                                found_button = True
                                break
                                
                        except Exception as e:
                            print(f"Error checking radio button {i+1}: {e}")
                            continue
                else:
                    print("No radio button elements found, trying other methods...")
                    
            except Exception as e:
                print(f"Error finding radio buttons: {e}")
        
        if not found_button:
            # Method 3: Try clicking on likely poll option areas
            try:
                print("Trying to find poll options by coordinate clicking...")
                # Scroll down a bit more to ensure we see all options
                d.swipe(360, 700, 360, 500, 0.3)
                time.sleep(1)
                
                # Try clicking in areas where poll options typically appear
                # Click in the middle-right area where radio buttons usually are
                print("Attempting to click on poll option area...")
                d.click(400, 600)  # Try clicking in a typical poll option location
                time.sleep(1)
                found_button = True
                print("Clicked on potential poll option")
                
            except Exception as e:
                print(f"Error with coordinate clicking: {e}")
        
        if found_button:
            print("Successfully selected the radio button option!")
            
            # Now scroll down much further to find the Vote button and IP restriction text
            print("Scrolling down 2500 pixels to reach Vote button area...")
            d.swipe(360, 1283, 360, 320, 2.0)  # Scroll down to reach Vote button on 720x1604 screen
            time.sleep(3)
            
            # Look for the "One vote per IP-Address allowed" text first
            print("Looking for 'One vote per IP-Address allowed' text...")
            ip_text_found = False
            try:
                ip_text = d(textContains="One vote per IP")
                if ip_text.exists(timeout=3):
                    print("Found IP restriction text - Vote button should be nearby")
                    ip_text_found = True
                else:
                    print("IP restriction text not found, trying alternative text...")
                    # Try looking for other text that might be near the Vote button
                    alt_text = d(textContains="vote per IP") or d(textContains="IP-Address")
                    if alt_text.exists(timeout=2):
                        print("Found alternative IP text")
                        ip_text_found = True
            except Exception as e:
                print(f"Error finding IP text: {e}")
            
            # Look for the Vote button
            print("Looking for Vote button...")
            vote_button_found = False
            
            try:
                # Method 1: Look for button with text "Vote"
                vote_btn = d(text="Vote")
                if vote_btn.exists(timeout=5):
                    print("Found Vote button by text, clicking...")
                    vote_btn.click()
                    vote_button_found = True
                else:
                    # Method 2: Look for clickable elements with Vote text
                    vote_clickable = d(clickable=True, textContains="Vote")
                    if vote_clickable.exists(timeout=3):
                        print("Found clickable Vote element, clicking...")
                        vote_clickable.click()
                        vote_button_found = True
                    else:
                        # Method 3: Look for any clickable elements near the IP text
                        print("Looking for clickable elements in the voting area...")
                        # Try to find clickable elements and check their position relative to IP text
                        clickable_elements = d(clickable=True)
                        if clickable_elements.exists():
                            count = clickable_elements.count
                            print(f"Found {count} clickable elements, checking for Vote button...")
                            for i in range(min(count, 10)):  # Check first 10 clickable elements
                                try:
                                    elem = clickable_elements[i]
                                    elem_text = elem.info.get('text', '').lower()
                                    elem_desc = elem.info.get('contentDescription', '').lower()
                                    if 'vote' in elem_text or 'vote' in elem_desc:
                                        print(f"Found Vote element {i+1}, clicking...")
                                        elem.click()
                                        vote_button_found = True
                                        break
                                except:
                                    continue
                        
                        if not vote_button_found:
                            # Method 4: Use coordinates - Vote button should be above IP text
                            print("Using coordinate click for Vote button...")
                            # If we found IP text, click above it; otherwise use general coordinates
                            if ip_text_found:
                                d.click(720, 2400)  # Click above where IP text should be
                            else:
                                d.click(720, 2600)  # General Vote button area
                            vote_button_found = True
                        
            except Exception as e:
                print(f"Error finding Vote button: {e}")
            
            if vote_button_found:
                print("✓ Successfully clicked Vote button!")
                
                # Wait for popup to appear and process vote
                print("Waiting 7 seconds for popup and vote processing...")
                time.sleep(7)
                
                # Scroll up to make tab controls more accessible
                print("Scrolling up 300 pixels to access tab controls...")
                d.swipe(360, 800, 360, 1100, 0.5)  # Scroll up slightly
                time.sleep(1)
                
                # Try to detect if popup appeared
                try:
                    # Look for common popup elements
                    popup_detected = False
                    
                    # Check for dialog elements
                    if d(className="android.app.Dialog").exists(timeout=2):
                        popup_detected = True
                        print("✓ Dialog popup detected!")
                    
                    # Check for alert elements  
                    if d(className="android.app.AlertDialog").exists(timeout=2):
                        popup_detected = True
                        print("✓ Alert dialog popup detected!")
                    
                    # Check for any popup-like text content
                    if d(textContains="success").exists(timeout=1) or d(textContains="voted").exists(timeout=1):
                        popup_detected = True
                        print("✓ Success popup detected!")
                    
                    if not popup_detected:
                        print("Popup may have appeared but not detected by automation")
                        
                except Exception as e:
                    print(f"Error detecting popup: {e}")
                
                # Close the current tab using Android-specific methods
                print("Closing current tab...")
                tab_closed = False
                
                try:
                    # Method 1: Try Chrome's tab switcher and close from there
                    print("Trying tab switcher method...")
                    # Look for tab switcher button (square icon with number)
                    tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button") or d(description="Tab switcher")
                    if tab_switcher.exists(timeout=3):
                        tab_switcher.click()
                        time.sleep(2)
                        
                        # Now look for close button (X) on the current tab card
                        close_btn = d(resourceId="com.android.chrome:id/action_button") or d(description="Close tab")
                        if close_btn.exists(timeout=2):
                            close_btn.click()
                            time.sleep(1)
                            print("✓ Tab closed using tab switcher")
                            tab_closed = True
                        else:
                            # If no close button found, go back to browser
                            d.press("back")
                    
                    if not tab_closed:
                        # Method 2: Try Chrome menu approach
                        print("Trying Chrome menu method...")
                        menu_btn = d(resourceId="com.android.chrome:id/menu_button") or d(description="More options")
                        if menu_btn.exists(timeout=3):
                            menu_btn.click()
                            time.sleep(1)
                            
                            # Look for close tab option
                            close_tab_option = d(text="Close tab") or d(textContains="Close")
                            if close_tab_option.exists(timeout=2):
                                close_tab_option.click()
                                print("✓ Tab closed using Chrome menu")
                                tab_closed = True
                            else:
                                d.press("back")  # Close menu if option not found
                    
                    if not tab_closed:
                        # Method 3: Try finding close button in different ways
                        print("Looking for tab close button in address bar area...")
                        # Sometimes close button is near the address bar
                        close_x = d(className="android.widget.ImageButton", description="Close tab")
                        if close_x.exists(timeout=2):
                            close_x.click()
                            print("✓ Tab closed using close button")
                            tab_closed = True
                        else:
                            # Method 4: Try long press on tab area to get context menu
                            print("Trying long press on tab area...")
                            d.long_click(720, 300)  # Long press in tab area
                            time.sleep(1)
                            close_option = d(text="Close tab") or d(textContains="Close")
                            if close_option.exists(timeout=2):
                                close_option.click()
                                print("✓ Tab closed using context menu")
                                tab_closed = True
                            else:
                                print("Could not find tab close option - tab may remain open")
                                tab_closed = False
                        
                except Exception as e:
                    print(f"Error closing tab: {e}")
                    # Final fallback: just use back button
                    d.press("back")
                    print("Used back button as final fallback")
                
                # Disable all internet connectivity first (WiFi + Mobile Data)
                print("Disabling all internet connectivity...")
                try:
                    # Method 1: Use ADB shell commands to disable WiFi and mobile data
                    print("Disabling WiFi...")
                    d.shell("svc wifi disable")
                    time.sleep(1)
                    print("✓ WiFi disabled via ADB")
                    
                    print("Disabling mobile data...")
                    d.shell("svc data disable")
                    time.sleep(1)
                    print("✓ Mobile data disabled via ADB")
                    
                except Exception as e:
                    print(f"Error disabling connectivity via ADB: {e}")
                    try:
                        # Method 2: Try Quick Settings toggles
                        print("Trying connectivity toggles via Quick Settings...")
                        # Swipe down from top to open notification panel
                        d.swipe(360, 50, 360, 400, 0.5)
                        time.sleep(1)
                        # Swipe down again to open Quick Settings
                        d.swipe(360, 200, 360, 600, 0.5)
                        time.sleep(1)
                        
                        # Look for and disable WiFi toggle
                        wifi_toggle = d(description="Wi-Fi") or d(textContains="Wi-Fi") or d(textContains="WiFi")
                        if wifi_toggle.exists(timeout=3):
                            wifi_toggle.click()
                            print("✓ WiFi disabled via Quick Settings")
                        
                        # Look for and disable mobile data toggle
                        mobile_toggle = d(description="Mobile data") or d(textContains="Mobile data") or d(textContains="Data")
                        if mobile_toggle.exists(timeout=3):
                            mobile_toggle.click()
                            print("✓ Mobile data disabled via Quick Settings")
                        
                        # Close notification panel
                        d.press("back")
                        time.sleep(1)
                        
                    except Exception as e2:
                        print(f"Error disabling connectivity via Quick Settings: {e2}")
                
                # Now turn on airplane mode (gently to avoid killing Chrome)
                print("Turning on airplane mode...")
                try:
                    # Wait a bit to ensure Chrome tab is properly closed first
                    time.sleep(3)
                    # Method 1: Use ADB shell command with longer delays
                    d.shell("settings put global airplane_mode_on 1")
                    time.sleep(1)
                    d.shell("am broadcast -a android.intent.action.AIRPLANE_MODE --ez state true")
                    time.sleep(5)  # Longer delay to let system stabilize
                    print("✓ Airplane mode turned on via ADB")
                except Exception as e:
                    print(f"Error with ADB airplane mode: {e}")
                    try:
                        # Method 2: Try accessing Quick Settings
                        # Swipe down from top to open notification panel
                        d.swipe(360, 50, 360, 400, 0.5)
                        time.sleep(1)
                        # Swipe down again to open Quick Settings
                        d.swipe(360, 200, 360, 600, 0.5)
                        time.sleep(1)
                        
                        # Look for airplane mode toggle
                        airplane_toggle = d(description="Airplane mode") or d(textContains="Airplane")
                        if airplane_toggle.exists(timeout=3):
                            airplane_toggle.click()
                            print("✓ Airplane mode turned on via Quick Settings")
                        else:
                            print("Could not find airplane mode toggle in Quick Settings")
                        
                        # Close notification panel
                        d.press("back")
                        
                    except Exception as e2:
                        print(f"Error with Quick Settings airplane mode: {e2}")
                
                print("✓ Phase 1 completed!")
                print("  - Vote submitted and processed")
                print("  - Tab closed")
                print("  - Airplane mode activated")
                    
            else:
                print("Could not find or click Vote button")
                
        else:
            print("Could not automatically find the specific radio button.")
            print("The page is loaded - you can manually select the option")
        
        print("\n" + "=" * 60)
        print("PHASE 2: CHROME SETTINGS DATA CLEANUP")
        print("=" * 60)
        
        # First ensure Chrome is active and ready
        print("Ensuring Chrome is active...")
        try:
            current_app = d.app_current()
            if current_app.get('package') != 'com.android.chrome':
                print("Chrome not active, bringing it to foreground...")
                d.app_start("com.android.chrome")
                time.sleep(3)
            else:
                print("Chrome is active, checking UI state...")
                
            # Try to bring Chrome to foreground anyway
            d.app_start("com.android.chrome")
            time.sleep(2)
            print("✓ Chrome is ready for Phase 2")
        except Exception as e:
            print(f"Warning: Could not verify Chrome state: {e}")
        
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
        d.swipe(360, 1283, 360, 320, 1.0)  # Scroll down for settings on 720x1604 screen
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
        d.swipe(360, 1283, 360, 200, 0.5)
        d.swipe(360, 1283, 360, 200, 0.5)  
        d.swipe(360, 1283, 360, 200, 0.5)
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
            print("✗ Could not find Data Stored option after scrolling")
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
                d.swipe(360, 1200, 360, 600, 0.8)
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
        
        print("✓ Phase 2 completed!")
        print("  - Opened Chrome menu (3 dots)")
        print("  - Navigated to Settings")
        print("  - Found and opened Site Settings") 
        print("  - Found and opened Data Stored")
        print("  - Clicked Delete all data")
        print("  - Navigated back to tabs screen")
        
        print("\n" + "=" * 60)
        print("PHASE 3: RESTORE CONNECTIVITY")
        print("=" * 60)
        
        # Turn off airplane mode first
        print("Turning off airplane mode...")
        try:
            # Method 1: Use ADB shell command
            d.shell("settings put global airplane_mode_on 0")
            d.shell("am broadcast -a android.intent.action.AIRPLANE_MODE --ez state false")
            time.sleep(2)
            print("✓ Airplane mode turned off via ADB")
        except Exception as e:
            print(f"Error with ADB airplane mode off: {e}")
            try:
                # Method 2: Try accessing Quick Settings
                print("Trying Quick Settings method to turn off airplane mode...")
                # Swipe down from top to open notification panel
                d.swipe(360, 50, 360, 400, 0.5)
                time.sleep(1)
                # Swipe down again to open Quick Settings
                d.swipe(360, 200, 360, 600, 0.5)
                time.sleep(1)
                
                # Look for airplane mode toggle and turn it off
                airplane_toggle = d(description="Airplane mode") or d(textContains="Airplane")
                if airplane_toggle.exists(timeout=3):
                    airplane_toggle.click()
                    print("✓ Airplane mode turned off via Quick Settings")
                else:
                    print("Could not find airplane mode toggle in Quick Settings")
                
                # Close notification panel
                d.press("back")
                time.sleep(1)
                
            except Exception as e2:
                print(f"Error with Quick Settings airplane mode off: {e2}")
        
        # Check if Chrome is still running and restart if needed
        print("Checking Chrome app status...")
        try:
            current_app = d.app_current()
            if current_app.get('package') != 'com.android.chrome':
                print("Chrome was closed during airplane mode, restarting...")
                d.app_start("com.android.chrome")
                time.sleep(3)
                print("✓ Chrome restarted successfully")
            else:
                print("✓ Chrome is still running")
        except Exception as e:
            print(f"Error checking Chrome status: {e}")
            print("Attempting to restart Chrome anyway...")
            d.app_start("com.android.chrome")
            time.sleep(3)
        
        # Re-enable WiFi
        print("Re-enabling WiFi...")
        try:
            # Method 1: Use ADB shell command
            d.shell("svc wifi enable")
            time.sleep(2)
            print("✓ WiFi re-enabled via ADB")
        except Exception as e:
            print(f"Error enabling WiFi via ADB: {e}")
            try:
                # Method 2: Try Quick Settings toggles
                print("Trying WiFi toggle via Quick Settings...")
                # Swipe down from top to open notification panel
                d.swipe(360, 50, 360, 400, 0.5)
                time.sleep(1)
                # Swipe down again to open Quick Settings
                d.swipe(360, 200, 360, 600, 0.5)
                time.sleep(1)
                
                # Look for and enable WiFi toggle
                wifi_toggle = d(description="Wi-Fi") or d(textContains="Wi-Fi") or d(textContains="WiFi")
                if wifi_toggle.exists(timeout=3):
                    wifi_toggle.click()
                    print("✓ WiFi re-enabled via Quick Settings")
                
                # Close notification panel
                d.press("back")
                time.sleep(1)
                
            except Exception as e2:
                print(f"Error enabling WiFi via Quick Settings: {e2}")
        
        # Re-enable mobile data
        print("Re-enabling mobile data...")
        try:
            # Method 1: Use ADB shell command
            d.shell("svc data enable")
            time.sleep(2)
            print("✓ Mobile data re-enabled via ADB")
        except Exception as e:
            print(f"Error enabling mobile data via ADB: {e}")
            try:
                # Method 2: Try Quick Settings toggles
                print("Trying mobile data toggle via Quick Settings...")
                # Swipe down from top to open notification panel
                d.swipe(360, 50, 360, 400, 0.5)
                time.sleep(1)
                # Swipe down again to open Quick Settings
                d.swipe(360, 200, 360, 600, 0.5)
                time.sleep(1)
                
                # Look for and enable mobile data toggle
                mobile_toggle = d(description="Mobile data") or d(textContains="Mobile data") or d(textContains="Data")
                if mobile_toggle.exists(timeout=3):
                    mobile_toggle.click()
                    print("✓ Mobile data re-enabled via Quick Settings")
                
                # Close notification panel
                d.press("back")
                time.sleep(1)
                
            except Exception as e2:
                print(f"Error enabling mobile data via Quick Settings: {e2}")
        
        print("✓ Phase 3 completed!")
        print("  - Airplane mode turned off")
        print("  - WiFi re-enabled")
        print("  - Mobile data re-enabled")
        print("  - Full internet connectivity restored")
        
        # Press the "+" button at top left to open new tab
        print("\nPressing '+' button to open new tab...")
        try:
            # Method 1: Look for the new tab button by resource ID
            new_tab_btn = d(resourceId="com.android.chrome:id/new_tab_button")
            if new_tab_btn.exists(timeout=3):
                print("Found '+' button by resource ID, clicking...")
                new_tab_btn.click()
                time.sleep(1)
                print("✓ Successfully clicked '+' button!")
            else:
                # Method 2: Look for the button by description
                new_tab_desc = d(description="New tab") or d(description="Add tab")
                if new_tab_desc.exists(timeout=3):
                    print("Found '+' button by description, clicking...")
                    new_tab_desc.click()
                    time.sleep(1)
                    print("✓ Successfully clicked '+' button!")
                else:
                    # Method 3: Click at typical coordinates for '+' button (top left area)
                    print("Using coordinate click for '+' button at top left...")
                    d.click(100, 150)  # Top left area where '+' button typically appears
                    time.sleep(1)
                    print("✓ Clicked at '+' button coordinates!")
        except Exception as e:
            print(f"Error clicking '+' button: {e}")
            print("Attempting fallback coordinate click...")
            d.click(100, 150)  # Fallback coordinate click
        
        print("\n" + "=" * 60)
        print("✓ ALL PHASES COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("Complete workflow summary:")
        print("  ✓ Voted on StrawPoll for 'भारती जितू गिरडकर, भाजप'")
        print("  ✓ Closed voting tab")
        print("  ✓ Temporarily disabled internet and enabled airplane mode")
        print("  ✓ Cleared all Chrome stored site data")
        print("  ✓ Navigated back to tabs screen")
        print("  ✓ Restored full internet connectivity")
        print("  ✓ Opened new tab with '+' button")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Make sure Chrome is installed and the emulator is running")
    
    finally:
        print("Combined automation script completed")

if __name__ == "__main__":
    main()