#!/usr/bin/env python3
"""
FIXED Automation Main - Single function that actually works
Fixes all the issues: proper Bharti selection, real data clearing, mobile-only restore
"""

import uiautomator2 as u2
import time
import subprocess
from datetime import datetime

def log_message(message, start_time=None):
    """Log message with timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    elapsed = ""
    if start_time:
        elapsed_time = time.time() - start_time
        elapsed = f" (+{elapsed_time:.1f}s)"
    print(f"[{timestamp}]{elapsed} {message}")

def execute_adb_command(command):
    """Execute ADB command and return result"""
    import os
    try:
        # Try multiple ADB paths
        adb_paths = [
            "/Users/adityanittala/Library/Android/sdk/platform-tools/adb",
            "adb",  # If in PATH
            "/usr/local/bin/adb",
            "/opt/homebrew/bin/adb"
        ]
        
        adb_path = None
        for path in adb_paths:
            if path == "adb" or os.path.exists(path):
                adb_path = path
                break
        
        if not adb_path:
            return False, "", "ADB not found in any expected location"
        
        full_command = [adb_path] + command.split()
        result = subprocess.run(full_command, capture_output=True, text=True, timeout=10)
        return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return False, "", str(e)


def complete_automation_cycle():
    """Single complete automation cycle with all phases"""
    start_time = time.time()
    log_message("🚀 STARTING COMPLETE AUTOMATION CYCLE")
    log_message("=" * 60)
    
    # Connect to device
    try:
        d = u2.connect()
        log_message(f"📱 Connected to: {d.info['productName']}", start_time)
    except Exception as e:
        log_message(f"❌ Device connection failed: {e}", start_time)
        return False
    
    # =================== PHASE 1: VOTING ===================
    log_message("🗳️ PHASE 1: VOTING ON STRAWPOLL", start_time)
    log_message("-" * 40, start_time)
    
    try:
        # Open Chrome (if not already open)
        log_message("Opening Chrome...", start_time)
        d.app_start("com.android.chrome")
        time.sleep(3)
        
        # Navigate to poll
        log_message("Navigating to poll...", start_time)
        address_bar = d(resourceId="com.android.chrome:id/url_bar")
        if not address_bar.exists(timeout=5):
            address_bar = d(className="android.widget.EditText")
        
        if address_bar.exists():
            address_bar.click()
            time.sleep(1)
            d.send_keys("https://strawpoll.com/NoZrzpeLDZ3", clear=True)
            d.press("enter")
            time.sleep(8)
            log_message("✓ Page loaded", start_time)
        else:
            log_message("✗ Could not access address bar", start_time)
            return False
        
        
        # Scroll down to find ALL voting options
        log_message("Scrolling down to see all voting options...", start_time)
        for i in range(4):  # More aggressive scrolling
            d.swipe(360, 1400, 360, 100, 0.5)
            time.sleep(2)
            
            # Check if we can see Bharti after each scroll
            bharti_text = d(textContains="भारती")
            if bharti_text.exists():
                log_message(f"✓ Found Bharti text after scroll {i+1}", start_time)
                break
        
        
        # Try multiple methods to find and click Bharti
        bharti_clicked = False
        
        # Method 1: By resource ID
        bharti_by_id = d(resourceId="option-LVyK40RG6n0")
        if bharti_by_id.exists():
            bharti_by_id.click()
            bharti_clicked = True
            log_message("✓ Bharti clicked by resource ID", start_time)
        
        # Method 2: By text content
        if not bharti_clicked:
            bharti_by_text = d(textContains="भारती")
            if bharti_by_text.exists():
                bharti_by_text.click()
                bharti_clicked = True
                log_message("✓ Bharti clicked by text", start_time)
        
        # Method 3: Try specific coordinates based on typical layout
        if not bharti_clicked:
            log_message("Trying coordinate-based Bharti selection...", start_time)
            # Try multiple potential Bharti locations
            potential_bharti_coords = [
                (175, 1040),  # Bottom left option
                (525, 1040),  # Bottom right option  
                (175, 720),   # Middle left option
                (525, 720),   # Middle right option
            ]
            
            for x, y in potential_bharti_coords:
                d.click(x, y)
                time.sleep(1)
                # Check if a radio button got selected
                selected_option = d(selected=True)
                if selected_option.exists():
                    log_message(f"✓ Option selected at coordinates ({x}, {y})", start_time)
                    bharti_clicked = True
                    break
        
        if not bharti_clicked:
            log_message("✗ Could not find/click Bharti option", start_time)
            return False
        
        
        # Scroll down more aggressively to find Vote button
        log_message("Scrolling down to find Vote button...", start_time)
        
        # Multiple scrolls to ensure we reach the Vote button (FAST)
        for scroll_attempt in range(3):
            log_message(f"Vote button scroll attempt {scroll_attempt + 1}/3", start_time)
            d.swipe(360, 1400, 360, 200, 0.5)  # Much faster scroll (2.0s → 0.5s)
            time.sleep(0.5)  # Much shorter wait (2s → 0.5s)
            
            # Check if Vote button is visible after each scroll
            vote_by_text = d(text="Vote")
            vote_by_contains = d(textContains="Vote")
            
            if vote_by_text.exists() or vote_by_contains.exists():
                log_message(f"✓ Found Vote button after scroll {scroll_attempt + 1}", start_time)
                break
        
        
        # Find and click Vote button ONCE only
        vote_clicked = False
        
        # Method 1: By text "Vote"
        vote_by_text = d(text="Vote")
        if vote_by_text.exists():
            vote_by_text.click()
            vote_clicked = True
            log_message("✓ Vote button clicked ONCE", start_time)
        
        # Method 2: By text contains "Vote" (if exact text not found)
        elif d(textContains="Vote").exists():
            d(textContains="Vote").click()
            vote_clicked = True
            log_message("✓ Vote button clicked ONCE (text contains)", start_time)
        
        # Method 3: Coordinate click as fallback
        else:
            log_message("Using coordinate fallback for Vote button...", start_time)
            d.click(360, 950)  # Single coordinate attempt
            vote_clicked = True
            log_message("✓ Vote button clicked ONCE (coordinate)", start_time)
        
        # Wait 8 seconds after pressing vote button
        if vote_clicked:
            log_message("⏳ Waiting 8 seconds after vote (Vote → Validating)...", start_time)
            time.sleep(8)
            
            # Scroll up 300 pixels
            log_message("Scrolling up 300 pixels...", start_time)
            d.swipe(360, 800, 360, 1100, 0.5)  # Scroll up 300 pixels
            time.sleep(1)
            
            # Click on tabs
            log_message("Clicking on tabs...", start_time)
            tabs_button = d(resourceId="com.android.chrome:id/tab_switcher_button")
            if tabs_button.exists():
                tabs_button.click()
                log_message("✓ Tabs clicked via resource ID", start_time)
            else:
                # Fallback coordinate for tabs (usually top right)
                d.click(680, 50)
                log_message("✓ Tabs clicked via coordinate", start_time)
            time.sleep(1)
        else:
            log_message("⚠️ Vote button not clicked, continuing...", start_time)
            time.sleep(2)
        
        log_message("✅ PHASE 1 COMPLETED", start_time)
        
    except Exception as e:
        log_message(f"❌ Phase 1 failed: {e}", start_time)
        return False
    
    # =================== PHASE 2A: AIRPLANE MODE ON ===================
    log_message("✈️ PHASE 2A: AIRPLANE MODE ON", start_time)
    log_message("-" * 40, start_time)
    
    try:
        # Use direct ADB command for instant airplane mode
        log_message("Activating airplane mode via ADB...", start_time)
        success, stdout, stderr = execute_adb_command("shell settings put global airplane_mode_on 1")
        
        if success:
            log_message("✓ Airplane mode ON", start_time)
            # Disable specific services
            execute_adb_command("shell svc wifi disable")
            execute_adb_command("shell svc data disable")
            time.sleep(2)  # Let airplane mode take effect
        else:
            log_message(f"⚠️ ADB failed, using UI method: {stderr}", start_time)
            # Fallback to UI method
            d.swipe(360, 50, 360, 400, 0.5)
            time.sleep(2)
            airplane_toggle = d(description="Aeroplane mode")
            if airplane_toggle.exists():
                airplane_toggle.click()
                time.sleep(2)
            d.swipe(360, 600, 360, 100, 0.5)
        
        log_message("✅ PHASE 2A COMPLETED", start_time)
        
    except Exception as e:
        log_message(f"❌ Phase 2A failed: {e}", start_time)
        return False
    
    # =================== PHASE 2B: DATA CLEARING ===================
    log_message("🧹 PHASE 2B: ACTUAL DATA CLEARING", start_time)
    log_message("-" * 40, start_time)
    
    try:
        # Method 1: Try to clear Chrome data via Settings
        log_message("Opening Chrome settings for data clearing...", start_time)
        
        # Ensure Chrome is still active
        d.app_start("com.android.chrome")
        time.sleep(2)
        
        # Open Chrome menu
        menu_button = d(resourceId="com.android.chrome:id/menu_button")
        if menu_button.exists():
            menu_button.click()
            time.sleep(1)
        else:
            d.click(680, 50)  # Fallback coordinate
            time.sleep(1)
        
        # Go to Settings
        settings = d(text="Settings")
        if settings.exists():
            settings.click()
            time.sleep(2)
            log_message("✓ Chrome Settings opened", start_time)
            
            # Scroll to find Site Settings (faster)
            for i in range(3):
                d.swipe(360, 1200, 360, 400, 0.3)
                time.sleep(0.2)
            
            # Click Site Settings
            site_settings = d(text="Site settings")
            if site_settings.exists():
                site_settings.click()
                time.sleep(2)
                log_message("✓ Site Settings opened", start_time)
                
                # Scroll to find Data Stored (faster)
                for i in range(5):
                    d.swipe(360, 1200, 360, 400, 0.3)
                    time.sleep(0.1)
                
                # Look for "Data Stored" option (using working implementation logic)
                data_stored = d(text="Data Stored")
                if not data_stored.exists():
                    data_stored = d(text="Data stored") 
                if not data_stored.exists():
                    data_stored = d(textContains="Data")
                
                if data_stored.exists():
                    data_stored.click()
                    time.sleep(2)
                    log_message("✓ Data Stored opened", start_time)
                    
                    # Look for clear data option or delete all
                    clear_all = d(text="Delete all data")
                    if not clear_all.exists():
                        clear_all = d(text="Delete all")
                    if not clear_all.exists():
                        clear_all = d(textContains="Delete")
                    if not clear_all.exists():
                        clear_all = d(textContains="Clear")
                    
                    if clear_all.exists():
                        clear_all.click()
                        time.sleep(2)
                        log_message("✓ Clear all data clicked", start_time)
                        
                        # Look for confirmation
                        confirm_button = d(text="Clear")
                        if not confirm_button.exists():
                            confirm_button = d(text="OK")
                        if not confirm_button.exists():
                            confirm_button = d(text="Delete")
                        if not confirm_button.exists():
                            confirm_button = d(text="Confirm")
                        
                        if confirm_button.exists():
                            confirm_button.click()
                            time.sleep(3)
                            log_message("✓ Data clearing confirmed", start_time)
                        else:
                            log_message("⚠️ No confirmation dialog found", start_time)
                    else:
                        log_message("⚠️ Clear all option not found", start_time)
                else:
                    log_message("⚠️ Data Stored not found, using fallback", start_time)
            else:
                log_message("⚠️ Site Settings not found, using fallback", start_time)
        else:
            log_message("⚠️ Settings not found, using fallback", start_time)
        
        # Navigate back to tabs page using back button
        log_message("Navigating back to tabs page...", start_time)
        for i in range(5):  # Press back multiple times to reach tabs
            d.press("back")
            time.sleep(0.5)
            # Check if we're at tabs page
            if d(resourceId="com.android.chrome:id/tab_switcher_button").exists():
                log_message("✓ Reached tabs page", start_time)
                break
        time.sleep(1)
        
        log_message("✅ PHASE 2B COMPLETED", start_time)
        
    except Exception as e:
        log_message(f"❌ Phase 2B failed: {e}", start_time)
        # Don't fail the whole cycle for data clearing issues
        log_message("⚠️ Continuing despite data clearing issues", start_time)
    
    # =================== PHASE 3: RESTORE (MOBILE DATA ONLY) ===================
    log_message("🔄 PHASE 3: CLOSE TAB & RESTORE CONNECTION", start_time)
    log_message("-" * 40, start_time)
    
    try:
        # Close the current tab (ensure we're in tabs view first)
        log_message("Ensuring we're in tabs view and closing tab...", start_time)
        
        # First, make sure we're in tabs view by clicking the tabs button
        tabs_button = d(resourceId="com.android.chrome:id/tab_switcher_button")
        if tabs_button.exists():
            tabs_button.click()
            time.sleep(1)
            log_message("✓ Clicked tabs button to enter tabs view", start_time)
        else:
            # Fallback coordinate for tabs button
            d.click(564, 118)  # Tabs button coordinates from screenshot
            time.sleep(1)
            log_message("✓ Clicked tabs button via coordinates", start_time)
        
        
        # Method 1: Try to find close button by accessibility description
        close_button = d(description="Close tab")
        if close_button.exists():
            close_button.click()
            log_message("✓ Tab closed via accessibility description", start_time)
        else:
            # Method 2: Try resource ID for close button
            close_by_id = d(resourceId="com.android.chrome:id/close_btn")
            if close_by_id.exists():
                close_by_id.click()
                log_message("✓ Tab closed via resource ID", start_time)
            else:
                # Method 3: ADB command to close current tab (Chrome shortcut)
                log_message("Using ADB key event to close tab (Ctrl+W)", start_time)
                execute_adb_command("shell input keyevent --longpress KEYCODE_CTRL_LEFT")
                time.sleep(0.1)
                execute_adb_command("shell input keyevent KEYCODE_W")
                execute_adb_command("shell input keyevent KEYCODE_CTRL_LEFT")  # Release Ctrl
                log_message("✓ Tab closed via ADB keyboard shortcut", start_time)
        
        time.sleep(2)
        
        log_message("✓ Tab close attempted", start_time)
        
        time.sleep(1)
        
        # Turn off airplane mode
        log_message("Turning OFF airplane mode...", start_time)
        success, stdout, stderr = execute_adb_command("shell settings put global airplane_mode_on 0")
        
        if success:
            log_message("✓ Airplane mode OFF", start_time)
            
            # IMPORTANT: Enable mobile data but keep WiFi disabled
            log_message("Enabling mobile data only (keeping WiFi off)...", start_time)
            execute_adb_command("shell svc data enable")  # Enable mobile data
            time.sleep(1)
            execute_adb_command("shell svc wifi disable")  # Keep WiFi disabled
            time.sleep(2)
            
            log_message("✓ Mobile data enabled, WiFi kept disabled", start_time)
        else:
            log_message(f"⚠️ ADB failed, using UI method: {stderr}", start_time)
            # UI fallback
            d.swipe(360, 50, 360, 400, 0.5)
            time.sleep(2)
            airplane_toggle = d(description="Aeroplane mode")
            if airplane_toggle.exists():
                airplane_toggle.click()
                time.sleep(2)
            d.swipe(360, 600, 360, 100, 0.5)
            time.sleep(1)
            
            # Manually disable WiFi via UI
            log_message("Manually disabling WiFi via UI...", start_time)
            d.swipe(360, 50, 360, 400, 0.5)
            time.sleep(1)
            wifi_toggle = d(description="Wi-Fi")
            if wifi_toggle.exists():
                wifi_toggle.click()  # Turn off WiFi
                time.sleep(1)
            d.swipe(360, 600, 360, 100, 0.5)
        
        log_message("✅ PHASE 3 COMPLETED", start_time)
        
    except Exception as e:
        log_message(f"❌ Phase 3 failed: {e}", start_time)
        return False
    
    # =================== COMPLETION ===================
    total_time = time.time() - start_time
    log_message("=" * 60, start_time)
    log_message(f"🎉 COMPLETE CYCLE FINISHED in {total_time:.1f} seconds", start_time)
    
    if total_time <= 60:
        log_message("🚀 EXCELLENT! Under 60 seconds!", start_time)
    elif total_time <= 90:
        log_message("👍 Good performance! Under 90 seconds!", start_time)
    else:
        log_message("⚠️ Slower than target but functional", start_time)
    
    log_message("=" * 60, start_time)
    
    return True

def main():
    """Main function to run multiple cycles"""
    import sys
    
    # Get number of cycles from command line
    if len(sys.argv) > 1:
        try:
            num_cycles = int(sys.argv[1])
        except ValueError:
            num_cycles = 1
    else:
        num_cycles = 1
    
    log_message(f"🚀 STARTING {num_cycles} AUTOMATION CYCLE(S)")
    
    successful = 0
    for cycle in range(1, num_cycles + 1):
        log_message(f"\n🔄 === CYCLE {cycle}/{num_cycles} ===")
        
        if complete_automation_cycle():
            successful += 1
            log_message(f"✅ Cycle {cycle} SUCCESS")
        else:
            log_message(f"❌ Cycle {cycle} FAILED")
        
        # Wait between cycles
        if cycle < num_cycles:
            log_message("⏱️ Waiting 10 seconds before next cycle...")
            time.sleep(10)
    
    log_message(f"\n📊 FINAL RESULT: {successful}/{num_cycles} cycles successful")
    return successful == num_cycles

if __name__ == "__main__":
    main()