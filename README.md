# CPU Scheduling Simulator (CLI + Tkinter GUI)

A small educational project that demonstrates classic **CPU scheduling algorithms** with a Python command‑line simulator and a minimal **Tkinter GUI** for FCFS average time calculations.

> This repository packages the files you shared into a GitHub‑ready structure with a clear README, a Python‑friendly `.gitignore`, and an (empty) `requirements.txt` since no third‑party packages are needed.

## Features
- **Algorithms** (CLI):
  - FCFS (First‑Come, First‑Served)
  - Round Robin (simplified)
  - SJF (non‑preemptive, simplified)
  - SRT (simplified/non‑preemptive as per provided image logic)
  - HRRN (Highest Response Ratio Next)
  - MLFQ (simplified 3‑queue demo)
- **GUI (Tkinter):**
  - Add/Remove processes (arrival, burst)
  - Compute **Average Waiting Time** and **Average Turnaround Time** for FCFS

## Project Structure
```
.
├── cpu_scheduling_sim.py          # Your provided Python script (renamed)
├── report/OS Group Project.docx   # Your project report
├── requirements.txt               # No external dependencies
├── .gitignore                     # Python ignores
└── README.md                      # This file
```

## Quick Start

### 1) Prerequisites
- Python 3.9+ (any modern Python 3 works)
- Tkinter is part of the standard library on Windows/macOS. On some Linux distros you may need `sudo apt install python3-tk`.

### 2) Clone/Download & Run
```bash
# (If you already cloned the repo, cd into it)
python cpu_scheduling_sim.py
```

The script will:
- Run the **CLI simulator** first (prompts for number of processes; falls back to a demo if invalid)
- Then launch the **Tkinter GUI** (FCFS average time calculator)

### 3) Example (CLI)
You’ll see sections like:
```
FCFS:
Process 1 started at time ...
Process 1 completed at time ...
...

Round Robin:
...

SJF (Simplified Non-Preemptive):
...
```

### Notes & Caveats
- The **Round Robin** implementation iterates a list (no explicit ready queue). It prints *started/paused/completed* events.
- The **SRT** method behaves like non‑preemptive SJF per the provided logic; consider a true preemptive loop if you expand it.
- The **MLFQ** demo uses 3 queues and a fixed quantum of 2; logic for promotion/demotion is simplified to match your code.

## How to Run Only the GUI
If you want to only launch the GUI, you can add a guard or simply comment out the CLI section in `__main__` (the README keeps your original behavior for fidelity).

## License
Choose one (MIT/BSD/Apache‑2.0). If unsure, **MIT** is a friendly default.

---

### GitHub Upload (Web UI – simplest)
1. Create a new repo at GitHub → **New** → Repository name: `cpu-scheduling-simulator`
2. Keep it **Public** (or Private), click **Create repository**.
3. Click **Add file → Upload files** and drag these files/folders:
   - `cpu_scheduling_sim.py`
   - `report/OS Group Project.docx`
   - `requirements.txt`
   - `.gitignore`
   - `README.md`
4. **Commit changes**.

### Git (Command Line – optional)
```bash
git init
git add .
git commit -m "Initial commit: CPU scheduling simulator with GUI"
git branch -M main
git remote add origin https://github.com/<your-username>/cpu-scheduling-simulator.git
git push -u origin main
```

## Credits
- Original code and report by **Kalash Swami**.
