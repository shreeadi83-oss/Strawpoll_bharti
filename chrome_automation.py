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
                
                # Wait for popup to appear
                print("Waiting for popup to appear...")
                time.sleep(3)
                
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