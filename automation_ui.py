#!/usr/bin/env python3
"""
Automation UI - Run shell script multiple times with live logging
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import subprocess
import threading
import time
from datetime import datetime

class AutomationUI:
    def __init__(self, root):
        self.root = root
        self.root.title("StrawPoll Automation Controller")
        self.root.geometry("800x600")
        
        self.running = False
        self.current_run = 0
        self.total_runs = 0
        self.successful_runs = 0
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🗳️ StrawPoll Automation Controller", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Configuration", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(input_frame, text="Number of runs:").grid(row=0, column=0, padx=(0, 10))
        
        self.runs_var = tk.StringVar(value="5")
        self.runs_entry = ttk.Entry(input_frame, textvariable=self.runs_var, width=10)
        self.runs_entry.grid(row=0, column=1, padx=(0, 20))
        
        self.start_button = ttk.Button(input_frame, text="🚀 Start Automation", 
                                      command=self.start_automation)
        self.start_button.grid(row=0, column=2, padx=(0, 10))
        
        self.stop_button = ttk.Button(input_frame, text="⏹️ Stop", 
                                     command=self.stop_automation, state="disabled")
        self.stop_button.grid(row=0, column=3)
        
        # Status section
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="10")
        status_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.status_label = ttk.Label(status_frame, text="Ready to start", 
                                     font=("Arial", 12))
        self.status_label.grid(row=0, column=0, sticky=(tk.W,))
        
        self.progress_label = ttk.Label(status_frame, text="Runs: 0/0 | Success: 0", 
                                       font=("Arial", 10))
        self.progress_label.grid(row=1, column=0, sticky=(tk.W,))
        
        self.progress_bar = ttk.Progressbar(status_frame, mode='determinate')
        self.progress_bar.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        status_frame.columnconfigure(0, weight=1)
        
        # Log section
        log_frame = ttk.LabelFrame(main_frame, text="Live Logs", padding="10")
        log_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, wrap=tk.WORD, 
                                                 font=("Consolas", 9))
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Clear log button
        ttk.Button(log_frame, text="Clear Logs", 
                  command=self.clear_logs).grid(row=1, column=0, pady=(5, 0))
    
    def log_message(self, message):
        """Add message to log with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def clear_logs(self):
        """Clear the log text area"""
        self.log_text.delete(1.0, tk.END)
    
    def update_status(self, status_text):
        """Update status label"""
        self.status_label.config(text=status_text)
        
    def update_progress(self):
        """Update progress bar and labels"""
        self.progress_label.config(
            text=f"Runs: {self.current_run}/{self.total_runs} | Success: {self.successful_runs}"
        )
        
        if self.total_runs > 0:
            progress = (self.current_run / self.total_runs) * 100
            self.progress_bar['value'] = progress
    
    def start_automation(self):
        """Start the automation process"""
        try:
            self.total_runs = int(self.runs_var.get())
            if self.total_runs <= 0:
                raise ValueError("Number must be positive")
        except ValueError:
            self.log_message("❌ Please enter a valid positive number")
            return
        
        self.running = True
        self.current_run = 0
        self.successful_runs = 0
        
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        self.runs_entry.config(state="disabled")
        
        self.progress_bar['maximum'] = 100
        self.update_progress()
        
        self.log_message(f"🚀 Starting automation for {self.total_runs} runs")
        
        # Start automation in separate thread
        threading.Thread(target=self.run_automation, daemon=True).start()
    
    def stop_automation(self):
        """Stop the automation process"""
        self.running = False
        self.update_status("Stopping...")
        self.log_message("⏹️ Stop requested - will finish current run")
    
    def run_automation(self):
        """Main automation loop"""
        for run_num in range(1, self.total_runs + 1):
            if not self.running:
                self.log_message("🛑 Automation stopped by user")
                break
            
            self.current_run = run_num
            self.update_status(f"Running automation {run_num}/{self.total_runs}")
            self.update_progress()
            
            self.log_message(f"\n{'='*50}")
            self.log_message(f"🎯 STARTING RUN {run_num}/{self.total_runs}")
            self.log_message(f"{'='*50}")
            
            # Run the shell script
            success = self.run_shell_script()
            
            if success:
                self.successful_runs += 1
                self.log_message(f"✅ Run {run_num} completed successfully!")
            else:
                self.log_message(f"❌ Run {run_num} failed!")
            
            self.update_progress()
            
            # Wait between runs (except for the last one)
            if run_num < self.total_runs and self.running:
                self.log_message("⏱️ Waiting 10 seconds before next run...")
                for i in range(10):
                    if not self.running:
                        break
                    time.sleep(1)
        
        # Automation finished
        self.current_run = self.total_runs
        self.update_progress()
        
        if self.running:
            self.update_status("Completed!")
            self.log_message(f"\n🏁 AUTOMATION COMPLETED!")
            self.log_message(f"📊 Final Results: {self.successful_runs}/{self.total_runs} successful runs")
            
            success_rate = (self.successful_runs / self.total_runs) * 100
            if success_rate == 100:
                self.log_message("🎉 Perfect! All runs completed successfully!")
            elif success_rate >= 80:
                self.log_message("👍 Good success rate!")
            else:
                self.log_message("⚠️ Some issues encountered - check logs")
        
        # Re-enable controls
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.runs_entry.config(state="normal")
        self.running = False
    
    def run_shell_script(self):
        """Run the shell script and capture output"""
        try:
            process = subprocess.Popen(
                ['./run_phases.sh'],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Read output line by line
            for line in iter(process.stdout.readline, ''):
                if not self.running:
                    process.terminate()
                    return False
                
                # Clean up the line and log it
                clean_line = line.strip()
                if clean_line:
                    self.log_message(clean_line)
            
            process.wait()
            return process.returncode == 0
            
        except Exception as e:
            self.log_message(f"💥 Error running script: {e}")
            return False

def main():
    root = tk.Tk()
    app = AutomationUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()