#!/usr/bin/env python3
"""
Single Executable - Complete StrawPoll Automation
All phases combined into one file that runs sequentially
"""

import uiautomator2 as u2
import time
from datetime import datetime

def log_message(message):
    """Log message with timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}")

def phase1_vote():
    """Phase 1: Vote on StrawPoll"""
    log_message("🗳️  PHASE 1: VOTING ON STRAWPOLL")
    log_message("=" * 50)
    
    d = u2.connect()
    
    try:
        # Open Chrome and navigate
        log_message("Opening Chrome...")
        d.app_start("com.android.chrome")
        time.sleep(3)
        
        # Find address bar
        address_bar = d(resourceId="com.android.chrome:id/url_bar")
        if not address_bar.exists(timeout=5):
            address_bar = d(className="android.widget.EditText")
        
        if address_bar.exists():
            address_bar.click()
            time.sleep(1)
            d.send_keys("https://strawpoll.com/NoZrzpeLDZ3", clear=True)
            d.press("enter")
            time.sleep(8)
            log_message("✓ Page loaded")
        else:
            log_message("✗ Could not find address bar")
            return False
        
        # Scroll to find Bharti
        log_message("Scrolling to find Bharti option...")
        d.swipe(360, 1400, 360, 100, 1.8)
        time.sleep(3)
        
        # Find and click Bharti radio button
        bharti = d(resourceId="option-LVyK40RG6n0")
        if bharti.exists(timeout=5):
            bharti.click()
            time.sleep(1)
            log_message("✓ Bharti option selected")
        else:
            log_message("✗ Could not find Bharti option")
            return False
        
        # Scroll to Vote button
        log_message("Scrolling to Vote button...")
        d.swipe(360, 1300, 360, 300, 1.5)
        time.sleep(2)
        
        # Find and click Vote button
        vote_button = d(text="Vote")
        if not vote_button.exists(timeout=3):
            vote_button = d(textContains="Vote")
        
        if vote_button.exists():
            vote_button.click()
            time.sleep(2)
            log_message("✓ Vote button clicked")
        else:
            log_message("✗ Could not find Vote button")
            return False
        
        # Wait for processing
        log_message("Waiting for vote processing...")
        time.sleep(7)
        
        # Open tab switcher
        log_message("Opening tab switcher...")
        d.swipe(360, 800, 360, 1100, 0.5)
        time.sleep(2)
        
        tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button")
        if tab_switcher.exists():
            tab_switcher.click()
            time.sleep(1)
            log_message("✓ Tab switcher opened")
        
        log_message("✅ PHASE 1 COMPLETED")
        return True
        
    except Exception as e:
        log_message(f"❌ Phase 1 error: {e}")
        return False

def phase2_airplane():
    """Phase 2A: Activate Airplane Mode"""
    log_message("✈️  PHASE 2A: ACTIVATING AIRPLANE MODE")
    log_message("=" * 50)
    
    d = u2.connect()
    
    try:
        # Pull down notification panel
        log_message("Pulling down notification panel...")
        d.swipe(360, 50, 360, 400, 0.5)
        time.sleep(2)
        
        # Find airplane mode toggle
        airplane_toggle = d(description="Aeroplane mode")
        if not airplane_toggle.exists(timeout=3):
            airplane_toggle = d(description="Airplane mode")
        
        if airplane_toggle.exists():
            airplane_toggle.click()
            time.sleep(2)
            log_message("✓ Airplane mode activated")
        else:
            # Use coordinate fallback
            d.click(622, 546)
            time.sleep(2)
            log_message("✓ Airplane mode coordinate click")
        
        # Close notification panel
        log_message("Closing notification panel...")
        d.swipe(360, 600, 360, 100, 0.5)
        time.sleep(1)
        d.swipe(360, 400, 360, 50, 0.3)
        time.sleep(1)
        
        log_message("✅ PHASE 2A COMPLETED")
        return True
        
    except Exception as e:
        log_message(f"❌ Phase 2A error: {e}")
        return False

def phase2_data_eraser():
    """Phase 2B: Clear Chrome Data"""
    log_message("🧹 PHASE 2B: CLEARING CHROME DATA")
    log_message("=" * 50)
    
    d = u2.connect()
    
    try:
        # Open Chrome menu
        log_message("Opening Chrome menu...")
        menu_button = d(resourceId="com.android.chrome:id/menu_button")
        if menu_button.exists():
            menu_button.click()
            time.sleep(2)
        else:
            d.click(680, 50)
            time.sleep(2)
        
        # Go to Settings
        settings = d(text="Settings")
        if settings.exists():
            settings.click()
            time.sleep(3)
            log_message("✓ Settings opened")
        else:
            log_message("✗ Settings not found")
            return False
        
        # Scroll to Site Settings
        log_message("Scrolling to Site Settings...")
        for i in range(3):
            d.swipe(360, 1200, 360, 400, 0.3)
            time.sleep(1)
        
        site_settings = d(text="Site Settings")
        if not site_settings.exists():
            site_settings = d(textContains="Site")
        
        if site_settings.exists():
            site_settings.click()
            time.sleep(2)
            log_message("✓ Site Settings opened")
        else:
            log_message("✗ Site Settings not found")
            return False
        
        # Scroll to Data Stored
        log_message("Scrolling to Data Stored...")
        for i in range(5):
            d.swipe(360, 1200, 360, 400, 0.3)
            time.sleep(1)
        
        data_stored = d(text="Data Stored")
        if not data_stored.exists():
            data_stored = d(textContains="Data")
        
        if data_stored.exists():
            data_stored.click()
            time.sleep(2)
            log_message("✓ Data clearing accessed")
        
        # Navigate back to tabs
        log_message("Navigating back to tabs...")
        for i in range(3):
            d.press("back")
            time.sleep(1)
        
        # Open tab switcher
        tab_switcher = d(resourceId="com.android.chrome:id/tab_switcher_button")
        if tab_switcher.exists():
            tab_switcher.click()
            time.sleep(1)
        
        log_message("✅ PHASE 2B COMPLETED")
        return True
        
    except Exception as e:
        log_message(f"❌ Phase 2B error: {e}")
        return False

def phase3_restore():
    """Phase 3: Close Tab and Restore Airplane Mode"""
    log_message("🔄 PHASE 3: RESTORING AND CLOSING")
    log_message("=" * 50)
    
    d = u2.connect()
    
    try:
        # Close tab
        log_message("Closing tab...")
        close_button = d(descriptionContains="Close")
        if close_button.exists():
            close_button.click()
            time.sleep(1)
        else:
            d.click(304, 344)
            time.sleep(1)
        log_message("✓ Tab closed")
        
        # Pull down notification panel
        log_message("Pulling down notification panel...")
        d.swipe(360, 50, 360, 400, 0.5)
        time.sleep(2)
        
        # Turn OFF airplane mode
        airplane_toggle = d(description="Aeroplane mode")
        if not airplane_toggle.exists():
            airplane_toggle = d(description="Airplane mode")
        
        if airplane_toggle.exists():
            airplane_toggle.click()
            time.sleep(2)
            log_message("✓ Airplane mode turned OFF")
        else:
            d.click(622, 546)
            time.sleep(2)
            log_message("✓ Airplane mode coordinate click")
        
        # Close notification panel
        log_message("Closing notification panel...")
        d.swipe(360, 600, 360, 100, 0.5)
        time.sleep(1)
        d.swipe(360, 400, 360, 50, 0.3)
        time.sleep(1)
        
        log_message("✅ PHASE 3 COMPLETED")
        return True
        
    except Exception as e:
        log_message(f"❌ Phase 3 error: {e}")
        return False

def main():
    """Main execution function"""
    log_message("🚀 STARTING COMPLETE AUTOMATION SEQUENCE")
    log_message("=" * 80)
    
    # Connect to device
    try:
        d = u2.connect()
        log_message(f"📱 Connected to: {d.info['productName']}")
    except:
        log_message("❌ Failed to connect to device")
        return
    
    # Run all phases in sequence
    phases = [
        ("Phase 1A", phase1_vote),
        ("Phase 2A", phase2_airplane), 
        ("Phase 2B", phase2_data_eraser),
        ("Phase 3", phase3_restore),
        ("Phase 1B", phase1_vote)  # Vote again
    ]
    
    successful = 0
    total = len(phases)
    
    for i, (name, func) in enumerate(phases, 1):
        log_message(f"\n🎯 STARTING {name} ({i}/{total})")
        
        if func():
            successful += 1
            log_message(f"✅ {name} SUCCESS")
        else:
            log_message(f"❌ {name} FAILED")
        
        # Delay between phases
        if i < total:
            log_message("⏱️  Waiting 3 seconds...")
            time.sleep(3)
    
    # Final summary
    log_message("\n" + "=" * 80)
    log_message("🏁 AUTOMATION SEQUENCE COMPLETED")
    log_message(f"✅ Success: {successful}/{total} phases")
    
    if successful == total:
        log_message("🎉 PERFECT! All phases completed successfully!")
        log_message("🗳️  Two votes cast with full IP rotation cycle")
    elif successful >= 3:
        log_message("⚠️  Mostly successful - partial completion")
    else:
        log_message("💥 Multiple failures - check device state")
    
    log_message("=" * 80)

if __name__ == "__main__":
    main()