#!/usr/bin/env python3
"""
Command-line Automation Runner - Run shell script multiple times
"""

import subprocess
import time
from datetime import datetime

def log_message(message):
    """Log message with timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}")

def run_shell_script():
    """Run the shell script and return success status"""
    try:
        result = subprocess.run(
            ['./run_phases.sh'],
            capture_output=False,  # Show output directly
            timeout=300  # 5 minute timeout
        )
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        log_message("⏰ Script timed out")
        return False
    except Exception as e:
        log_message(f"💥 Error: {e}")
        return False

def main():
    print("=" * 60)
    print("🗳️  STRAWPOLL AUTOMATION RUNNER")
    print("=" * 60)
    
    # Get number of runs from command line or use default
    import sys
    if len(sys.argv) > 1:
        try:
            num_runs = int(sys.argv[1])
            if num_runs <= 0:
                print("Number must be positive. Using default: 3")
                num_runs = 3
        except ValueError:
            print("Invalid number. Using default: 3")
            num_runs = 3
    else:
        print("Usage: python3 automation_runner.py <number_of_runs>")
        print("Using default: 3 runs")
        num_runs = 3
    
    print(f"\n🚀 Starting automation for {num_runs} runs")
    print("=" * 60)
    
    successful_runs = 0
    
    for run_num in range(1, num_runs + 1):
        print(f"\n{'='*60}")
        print(f"🎯 STARTING RUN {run_num}/{num_runs}")
        print(f"{'='*60}")
        
        log_message(f"Running automation sequence {run_num}/{num_runs}")
        
        # Run the shell script
        if run_shell_script():
            successful_runs += 1
            log_message(f"✅ Run {run_num} completed successfully!")
        else:
            log_message(f"❌ Run {run_num} failed!")
        
        # Show current stats
        success_rate = (successful_runs / run_num) * 100
        print(f"\n📊 Current Stats: {successful_runs}/{run_num} successful ({success_rate:.1f}%)")
        
        # Wait between runs (except for the last one)
        if run_num < num_runs:
            log_message("⏱️ Waiting 10 seconds before next run...")
            for i in range(10, 0, -1):
                print(f"Next run in {i} seconds...", end="\r")
                time.sleep(1)
            print(" " * 30, end="\r")  # Clear the countdown
    
    # Final results
    print(f"\n{'='*60}")
    print("🏁 AUTOMATION COMPLETED!")
    print(f"📊 Final Results: {successful_runs}/{num_runs} successful runs")
    
    final_success_rate = (successful_runs / num_runs) * 100
    if final_success_rate == 100:
        print("🎉 Perfect! All runs completed successfully!")
    elif final_success_rate >= 80:
        print("👍 Good success rate!")
    else:
        print("⚠️ Some issues encountered - check the logs above")
    
    print("=" * 60)

if __name__ == "__main__":
    main()