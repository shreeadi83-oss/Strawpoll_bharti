#!/bin/bash

# Shell script to run mobile automation phases sequentially
# Phase sequence: 1 -> 2A -> 2B -> 3

echo "🚀 STARTING MOBILE AUTOMATION SEQUENCE"
echo "======================================"

# Function to log with timestamp
log_message() {
    echo "[$(date +'%H:%M:%S')] $1"
}

# Function to run a phase
run_phase() {
    local script=$1
    local phase_name=$2
    
    log_message "🎯 Starting $phase_name..."
    echo "--------------------------------------"
    
    if python3 "mobile/$script"; then
        log_message "✅ $phase_name completed successfully"
        return 0
    else
        log_message "❌ $phase_name failed"
        return 1
    fi
}

# Track success count
successful=0
total=4

# Phase 1: Initial Vote
if run_phase "phase1_robust.py" "Phase 1 - Initial Vote"; then
    ((successful++))
fi

echo ""
log_message "⏱️ Waiting 3 seconds..."
sleep 3

# Phase 2A: Airplane Mode
if run_phase "phase2_airplane.py" "Phase 2A - Airplane Mode ON"; then
    ((successful++))
fi

echo ""
log_message "⏱️ Waiting 3 seconds..."
sleep 3

# Phase 2B: Data Eraser
if run_phase "phase2_data_eraser.py" "Phase 2B - Clear Chrome Data"; then
    ((successful++))
fi

echo ""
log_message "⏱️ Waiting 3 seconds..."
sleep 3

# Phase 3: Restore
if run_phase "phase3_restore.py" "Phase 3 - Restore & Close"; then
    ((successful++))
fi

# Final summary
echo ""
echo "======================================"
log_message "🏁 AUTOMATION SEQUENCE COMPLETED"
log_message "✅ Success Rate: $successful/$total phases"

if [ $successful -eq $total ]; then
    log_message "🎉 PERFECT! All phases completed successfully!"
    log_message "🗳️ Complete vulnerability test cycle executed"
elif [ $successful -ge 3 ]; then
    log_message "⚠️ Mostly successful - partial completion"
else
    log_message "💥 Multiple failures - check individual phase files"
fi

echo "======================================"