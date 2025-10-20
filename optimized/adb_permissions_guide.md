# Android ADB Permissions for Airplane Mode Control

## Working Solutions for Non-Root Devices

### Option 1: Enable Developer Options Method
```bash
# First enable USB debugging and grant permission via computer
adb shell settings put global development_settings_enabled 1
```

### Option 2: Use System App Approach (Recommended)
```bash
# Grant WRITE_SECURE_SETTINGS to your app (replace com.your.app with actual package)
adb shell pm grant com.your.app android.permission.WRITE_SECURE_SETTINGS
```

### Option 3: Root Required Method (if device is rooted)
```bash
adb shell su -c "pm grant com.android.shell android.permission.WRITE_SECURE_SETTINGS"
```

### Option 4: Alternative Direct Commands (No Permission Grant Needed)
```bash
# These should work without special permissions on most devices
adb shell am start -a android.settings.AIRPLANE_MODE_SETTINGS
adb shell input keyevent KEYCODE_SPACE  # Toggle airplane mode in settings
```

### Option 5: Intent-Based Approach
```bash
# Send airplane mode broadcast (may work on some devices)
adb shell am broadcast -a android.intent.action.AIRPLANE_MODE --ez state true
adb shell am broadcast -a android.intent.action.AIRPLANE_MODE --ez state false
```

## Individual Commands (if the above doesn't work)
```bash
adb shell pm grant com.android.shell android.permission.WRITE_SECURE_SETTINGS
adb shell pm grant com.android.shell android.permission.WRITE_SETTINGS
adb shell pm grant com.android.shell android.permission.CHANGE_NETWORK_STATE
adb shell pm grant com.android.shell android.permission.CHANGE_WIFI_STATE
```

## Method 3: For older Android versions (may need root access)
```bash
adb shell su -c 'settings put global airplane_mode_on 1'
```

## Method 4: Alternative approach using broadcast
```bash
adb shell am broadcast -a android.intent.action.AIRPLANE_MODE --ez state true
```

## Verification commands:
```bash
# Check current airplane mode state (0=off, 1=on)
adb shell settings get global airplane_mode_on

# Detailed airplane mode status
adb shell dumpsys connectivity | grep -i airplane
```

## Tab Closing Alternatives (Non-UI Methods)

### Method 1: Accessibility Description
```python
close_button = d(description="Close tab")
if close_button.exists():
    close_button.click()
```

### Method 2: Resource ID
```python
close_by_id = d(resourceId="com.android.chrome:id/close_btn")
if close_by_id.exists():
    close_by_id.click()
```

### Method 3: ADB Keyboard Shortcut (Ctrl+W)
```python
execute_adb_command("shell input keyevent --longpress KEYCODE_CTRL_LEFT")
time.sleep(0.1)
execute_adb_command("shell input keyevent KEYCODE_W")
execute_adb_command("shell input keyevent KEYCODE_CTRL_LEFT")  # Release Ctrl
```

### Method 4: Force Close Chrome
```python
execute_adb_command("shell am force-stop com.android.chrome")
```

## Notes:
- Some permissions may require device to be rooted
- Different Android versions may have different permission requirements
- Always test permissions on your specific device/Android version