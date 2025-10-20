#!/usr/bin/env python3
"""
Automation Controller Module
Handles recursive execution of the Chrome automation script with progress tracking
"""

import subprocess
import time
import threading
from datetime import datetime
import queue

class AutomationController:
    def __init__(self, progress_callback=None, log_callback=None):
        """
        Initialize the automation controller
        
        Args:
            progress_callback: Function to call with progress updates (current, total, status)
            log_callback: Function to call with log messages
        """
        self.progress_callback = progress_callback
        self.log_callback = log_callback
        self.is_running = False
        self.should_stop = False
        self.current_run = 0
        self.total_runs = 0
        self.votes_cast = 0
        self.failed_runs = 0
        self.start_time = None
        self.thread = None
        
    def log(self, message):
        """Log a message with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        if self.log_callback:
            self.log_callback(log_message)
    
    def update_progress(self, status="Running..."):
        """Update progress and notify callback"""
        if self.progress_callback:
            self.progress_callback(self.current_run, self.total_runs, self.votes_cast, status)
    
    def run_single_automation(self):
        """
        Run a single instance of the automation script
        Returns True if successful, False if failed
        """
        try:
            self.log(f"Starting automation run {self.current_run}/{self.total_runs}...")
            
            # Run the combined automation script
            result = subprocess.run(
                ["python3", "combined_chrome_automation.py"],
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout per run
            )
            
            # Check if the script completed successfully
            if result.returncode == 0:
                # Look for success indicators in the output
                output = result.stdout.lower()
                if "successfully clicked vote button" in output and "all phases completed successfully" in output:
                    self.votes_cast += 1
                    self.log(f"✓ Run {self.current_run} completed successfully - Vote cast!")
                    return True
                else:
                    self.log(f"✗ Run {self.current_run} completed but may not have voted successfully")
                    return False
            else:
                self.log(f"✗ Run {self.current_run} failed with return code {result.returncode}")
                if result.stderr:
                    self.log(f"Error: {result.stderr[:200]}...")
                return False
                
        except subprocess.TimeoutExpired:
            self.log(f"✗ Run {self.current_run} timed out after 5 minutes")
            return False
        except Exception as e:
            self.log(f"✗ Run {self.current_run} failed with exception: {e}")
            return False
    
    def run_automation_loop(self, num_runs):
        """
        Main automation loop - runs in separate thread
        """
        self.total_runs = num_runs
        self.current_run = 0
        self.votes_cast = 0
        self.failed_runs = 0
        self.start_time = time.time()
        self.is_running = True
        self.should_stop = False
        
        self.log(f"Starting automation sequence: {num_runs} runs")
        self.update_progress("Initializing...")
        
        for run_number in range(1, num_runs + 1):
            if self.should_stop:
                self.log("Automation stopped by user")
                break
                
            self.current_run = run_number
            
            # Calculate estimated time remaining
            if run_number > 1:
                elapsed = time.time() - self.start_time
                avg_time_per_run = elapsed / (run_number - 1)
                remaining_runs = num_runs - run_number + 1
                est_remaining = avg_time_per_run * remaining_runs
                est_minutes = int(est_remaining // 60)
                status = f"Running... (~{est_minutes} min remaining)"
            else:
                status = "Running first automation..."
            
            self.update_progress(status)
            
            # Run the automation
            success = self.run_single_automation()
            
            if not success:
                self.failed_runs += 1
                
            # Brief pause between runs
            if run_number < num_runs and not self.should_stop:
                self.log("Waiting 2 seconds before next run...")
                time.sleep(2)
        
        # Final summary
        elapsed_total = time.time() - self.start_time
        minutes = int(elapsed_total // 60)
        seconds = int(elapsed_total % 60)
        
        self.log("=" * 50)
        self.log("AUTOMATION SEQUENCE COMPLETED")
        self.log("=" * 50)
        self.log(f"Total runs: {self.total_runs}")
        self.log(f"Successful votes: {self.votes_cast}")
        self.log(f"Failed runs: {self.failed_runs}")
        self.log(f"Success rate: {(self.votes_cast/self.total_runs)*100:.1f}%")
        self.log(f"Total time: {minutes}m {seconds}s")
        
        self.is_running = False
        self.update_progress("Completed")
    
    def start(self, num_runs):
        """Start the automation in a separate thread"""
        if self.is_running:
            self.log("Automation is already running!")
            return False
            
        self.thread = threading.Thread(target=self.run_automation_loop, args=(num_runs,))
        self.thread.daemon = True
        self.thread.start()
        return True
    
    def stop(self):
        """Stop the automation"""
        if self.is_running:
            self.log("Stopping automation...")
            self.should_stop = True
            return True
        return False
    
    def get_stats(self):
        """Get current statistics"""
        return {
            'current_run': self.current_run,
            'total_runs': self.total_runs,
            'votes_cast': self.votes_cast,
            'failed_runs': self.failed_runs,
            'is_running': self.is_running,
            'progress_percent': (self.current_run / self.total_runs * 100) if self.total_runs > 0 else 0
        }

# Test function
if __name__ == "__main__":
    def progress_callback(current, total, votes, status):
        print(f"Progress: {current}/{total} ({votes} votes) - {status}")
    
    def log_callback(message):
        print(f"LOG: {message}")
    
    controller = AutomationController(progress_callback, log_callback)
    
    # Test with 3 runs
    controller.start(3)
    
    # Wait for completion
    while controller.is_running:
        time.sleep(1)
    
    print("Test completed!")