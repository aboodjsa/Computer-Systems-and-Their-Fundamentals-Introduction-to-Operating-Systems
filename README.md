# Introduction to Operating Systems: Designing a Simple OS Task Manager

An educational project demonstrating core operating system concepts including CPU scheduling, process synchronization, memory management, and disk scheduling.

## Features

- **Process Scheduling:** FCFS and Round Robin with Gantt charts and waiting time analysis
- **Process Synchronization:** Race condition explanation and mutex-based mutual exclusion
- **Memory Management:** FIFO and LRU page replacement simulation
- **Disk Scheduling:** FCFS and SSTF head movement calculation

## Tech Stack

- Python 3 for verification script
- Markdown for written solution document

## Project Structure

```text
.
├── README.md             # Project documentation
├── SOLUTION.md           # Comprehensive solution with analysis, Gantt charts, and tables
└── verify_solution.py    # Python script to verify all calculations
```

## Usage

Run the verification script to see all calculations:

```bash
python verify_solution.py
```

On some systems, use:

```bash
python3 verify_solution.py
```

This will output:

- Gantt charts for FCFS and Round Robin scheduling
- Waiting time and turnaround time calculations
- FIFO and LRU page replacement traces
- FCFS and SSTF disk scheduling head movement calculations

## Solution Summary

| Part | Topic | Key Result |
|---|---|---|
| 1 | CPU Scheduling | Round Robin is more responsive because processes get CPU time in turns |
| 2 | Synchronization | Mutex prevents race conditions on the shared counter |
| 3 | Memory Management | FIFO and LRU both produce 6 page faults for the given reference string |
| 4 | Disk Scheduling | SSTF is more efficient than FCFS: 236 tracks vs 640 tracks |

## Author

Abood Jamal Salim
