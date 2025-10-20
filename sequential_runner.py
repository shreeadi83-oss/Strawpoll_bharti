#!/usr/bin/env python3
"""
Sequential Phase Runner - Runs tested phase files in sequence
"""

import subprocess
import time
from datetime import datetime

def log_message(message):
    """Log message with timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}")

def run_phase(script_name, phase_name):
    """Run a phase script and return success status"""
    log_message(f"🚀 Starting {phase_name}...")
    
    try:
        result = subprocess.run(
            ["python3", script_name],
            capture_output=True,
            text=True,
            timeout=120  # 2 minute timeout per phase
        )
        
        if result.returncode == 0:
            log_message(f"✅ {phase_name} completed successfully")
            if result.stdout:
                print(result.stdout)
            return True
        else:
            log_message(f"❌ {phase_name} failed with return code {result.returncode}")
            if result.stderr:
                print(f"Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        log_message(f"⏰ {phase_name} timed out")
        return False
    except Exception as e:
        log_message(f"💥 {phase_name} error: {e}")
        return False

def main():
    """Main execution function"""
    log_message("🎯 STARTING SEQUENTIAL PHASE EXECUTION")
    log_message("=" * 60)
    
    # Define the sequence of phases
    phases = [
        ("mobile/phase1_robust.py", "Phase 1A - Initial Vote"),
        ("mobile/phase2_airplane.py", "Phase 2A - Airplane Mode ON"), 
        ("mobile/phase2_data_eraser.py", "Phase 2B - Clear Chrome Data"),
        ("mobile/phase3_restore.py", "Phase 3 - Restore & Close"),
        ("mobile/phase1_robust.py", "Phase 1B - Second Vote")
    ]
    
    successful = 0
    total = len(phases)
    
    for i, (script, name) in enumerate(phases, 1):
        log_message(f"\n📋 PHASE {i}/{total}: {name}")
        log_message("-" * 40)
        
        if run_phase(script, name):
            successful += 1
        
        # Wait between phases (except after the last one)
        if i < total:
            log_message("⏱️  Waiting 3 seconds before next phase...")
            time.sleep(3)
    
    # Final summary
    log_message("\n" + "=" * 60)
    log_message("🏁 SEQUENTIAL EXECUTION COMPLETED")
    log_message(f"✅ Success Rate: {successful}/{total} phases")
    
    if successful == total:
        log_message("🎉 PERFECT! All phases completed successfully!")
        log_message("🗳️  Complete vulnerability test cycle executed")
    elif successful >= 3:
        log_message("⚠️  Mostly successful - partial completion")
    else:
        log_message("💥 Multiple failures - check individual phase files")
    
    log_message("=" * 60)

if __name__ == "__main__":
    main()