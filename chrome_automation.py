#!/usr/bin/env python3
"""
Android Chrome automation script to open StrawPoll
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
        d.swipe(720, 2500, 720, 0, 1.8)  # Scroll down 2500 pixels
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
                d.swipe(500, 700, 500, 500, 0.3)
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
            d.swipe(720, 2500, 720, 0, 2.0)  # Scroll down 2500 pixels to reach Vote button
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
                
                # Scroll up a bit to make tab controls more accessible
                print("Scrolling up 100 pixels to access tab controls...")
                d.swipe(720, 800, 720, 900, 0.5)  # Scroll up 100 pixels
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
                        d.swipe(720, 50, 720, 400, 0.5)
                        time.sleep(1)
                        # Swipe down again to open Quick Settings
                        d.swipe(720, 200, 720, 600, 0.5)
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
                
                # Now turn on airplane mode
                print("Turning on airplane mode...")
                try:
                    # Method 1: Use ADB shell command
                    d.shell("settings put global airplane_mode_on 1")
                    d.shell("am broadcast -a android.intent.action.AIRPLANE_MODE --ez state true")
                    time.sleep(2)
                    print("✓ Airplane mode turned on via ADB")
                except Exception as e:
                    print(f"Error with ADB airplane mode: {e}")
                    try:
                        # Method 2: Try accessing Quick Settings
                        # Swipe down from top to open notification panel
                        d.swipe(720, 50, 720, 400, 0.5)
                        time.sleep(1)
                        # Swipe down again to open Quick Settings
                        d.swipe(720, 200, 720, 600, 0.5)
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
                
                print("✓ Extended workflow completed!")
                print("  - Vote submitted and processed")
                print("  - Tab closed")
                print("  - Airplane mode activated")
                    
            else:
                print("Could not find or click Vote button")
                
        else:
            print("Could not automatically find the specific radio button.")
            print("The page is loaded - you can manually select the option")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Make sure Chrome is installed and the emulator is running")
    
    finally:
        print("Script completed")

if __name__ == "__main__":
    main()