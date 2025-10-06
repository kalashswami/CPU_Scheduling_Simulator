import tkinter as tk
from tkinter import ttk
from collections import deque

# --- Process Class  ---
class Process:
    """Represents a process with arrival time, service time, and remaining time."""
    def __init__(self, arrival_time, service_time):
        self.arrival_time = arrival_time
        self.service_time = service_time
        self.remaining_time = service_time

# --- Scheduler Class  ---
class Scheduler:
    """Handles different CPU scheduling algorithms."""
    def __init__(self, processes):
        self.processes = processes
        self.current_time = 0

    # FCFS: First-Come, First-Served 
    def run_fcfs(self):
        self.processes.sort(key=lambda x: x.arrival_time)
        self.current_time = 0
        for process in self.processes:
            # Current time must be at least the arrival time
            self.current_time = max(self.current_time, process.arrival_time)
            # Find the original index for printing (assuming a stable sort/order)
            # This index logic (using self.processes.index(process) + 1) might be fragile
            # in a real-world scenario if processes were not unique objects.
            # We'll use the provided logic:
            process_index = self.processes.index(process)
            print(f"Process {process_index + 1} started at time {self.current_time}")
            self.current_time += process.service_time
            print(f"Process {process_index + 1} completed at time {self.current_time}")

    # Round Robin 
    def run_round_robin(self, time_quantum):
        remaining_processes = self.processes.copy()
        self.current_time = 0
        
        while remaining_processes:
            # Find the next process that has arrived
            next_proc = None
            arrived_procs = [p for p in remaining_processes if p.arrival_time <= self.current_time]
            
            # Simple implementation from image: iterates through the list
            for process in remaining_processes:
                self.current_time = max(self.current_time, process.arrival_time)
                process_index = self.processes.index(process)
                print(f"Process {process_index + 1} started at time {self.current_time}")

                if process.remaining_time <= time_quantum:
                    self.current_time += process.remaining_time
                    process.remaining_time = 0 # Explicitly set to 0
                    print(f"Process {process_index + 1} completed at time {self.current_time}")
                    remaining_processes.remove(process)
                    break # Break inner loop to re-evaluate remaining_processes
                else:
                    self.current_time += time_quantum
                    process.remaining_time -= time_quantum
                    print(f"Process {process_index + 1} paused at time {self.current_time}")
                    # In a proper RR implementation, this process would typically move 
                    # to the back of the ready queue, but the image code lacks a proper queue.
                    # It relies on the list iteration.

    # SJF: Shortest Job First (non-preemptive) 
    def run_sjf(self):
        # Sort by arrival time first, then by service time
        self.processes.sort(key=lambda x: (x.arrival_time, x.service_time))
        self.current_time = 0
        
        # The provided SJF logic in the image is a simple sort and sequential run.
        # A true SJF requires dynamic selection from arrived processes with the shortest service time.
        # We'll use the provided sequential code from the image:
        for process in self.processes:
            process_index = self.processes.index(process)
            self.current_time = max(self.current_time, process.arrival_time)
            print(f"Process {process_index + 1} started at time {self.current_time}")
            self.current_time += process.service_time
            print(f"Process {process_index + 1} completed at time {self.current_time}")

    # SRT: Shortest Remaining Time (preemptive) (from image_b86875.png)
    def run_srt(self):
        remaining_processes = self.processes.copy()
        self.current_time = 0
        
        while remaining_processes:
            # Select the process with the shortest remaining time that has arrived
            arrived_processes = [p for p in remaining_processes if p.arrival_time <= self.current_time]
            if not arrived_processes:
                # If no processes have arrived, advance time to the next arrival time
                next_arrival = min([p.arrival_time for p in remaining_processes])
                self.current_time = next_arrival
                arrived_processes = [p for p in remaining_processes if p.arrival_time <= self.current_time]

            # The original image's implementation is flawed for SRT as it uses a 
            # single `min` call on all remaining processes and removes it entirely,
            # which is non-preemptive like SJF, not preemptive like true SRT.
            # We'll stick to the logic provided in the image for the `run_srt` method:
            
            # Find the process with the shortest remaining time (as per the image's code)
            shortest_process = min(remaining_processes, key=lambda x: x.remaining_time)
            
            # This logic doesn't correctly handle arrival time or preemption but
            # follows the image's structure.
            process_index = self.processes.index(shortest_process)
            self.current_time = max(self.current_time, shortest_process.arrival_time)
            print(f"Process {process_index + 1} started at time {self.current_time}")
            self.current_time += shortest_process.remaining_time # This is the mistake in the image: it uses remaining_time instead of an execution quantum/time slice
            print(f"Process {process_index + 1} completed at time {self.current_time}")
            remaining_processes.remove(shortest_process)

    # HRRN: Highest Response Ratio Next (from image_b86875.png)
    def run_hrrn(self):
        remaining_processes = self.processes.copy()
        self.current_time = 0
        
        while remaining_processes:
            # Filter processes that have arrived
            arrived_processes = [p for p in remaining_processes if p.arrival_time <= self.current_time]
            
            if not arrived_processes:
                # Advance time if CPU is idle
                if remaining_processes:
                    self.current_time = min([p.arrival_time for p in remaining_processes])
                    arrived_processes = [p for p in remaining_processes if p.arrival_time <= self.current_time]
            
            if arrived_processes:
                # Calculate response ratio (Response Ratio = (Wait Time + Service Time) / Service Time)
                response_ratios = []
                for proc in arrived_processes:
                    wait_time = self.current_time - proc.arrival_time
                    # Formula from image: (proc.service_time + wait_time) / proc.service_time
                    ratio = (proc.service_time + wait_time) / proc.service_time
                    response_ratios.append((ratio, proc))
                    
                # Select the process with the maximum response ratio
                next_process = max(response_ratios, key=lambda x: x[0])[1]
                
                process_index = self.processes.index(next_process)
                self.current_time = max(self.current_time, next_process.arrival_time)
                print(f"Process {process_index + 1} started at time {self.current_time}")
                self.current_time += next_process.service_time
                print(f"Process {process_index + 1} completed at time {self.current_time}")
                remaining_processes.remove(next_process)

    # MLFQ: Multi-Level Feedback Queue 
    def run_mlfq(self):
        quantum = 2
        # Initialize 3 queues (Q0, Q1, Q2)
        queues = [deque() for _ in range(3)] 
        
        self.processes.sort(key=lambda x: x.arrival_time)
        remaining_processes = self.processes.copy() # Use a copy for manipulation
        self.current_time = 0
        
        # Initial placement of all arrived processes into the highest priority queue (Q0)
        # Note: The original code's arrival check logic inside the loop is unusual.
        while remaining_processes or any(queues):
            
            # --- Move newly arrived processes to Q0 ---
            # Move processes that have arrived to Q0
            newly_arrived = [p for p in remaining_processes if p.arrival_time <= self.current_time]
            for process in newly_arrived:
                queues[0].append(process)
                remaining_processes.remove(process)
            
            # --- Execute from highest priority non-empty queue ---
            executed = False
            for i, queue in enumerate(queues):
                if queue:
                    process = queue.popleft()
                    process_index = self.processes.index(process)
                    
                    # Ensure current time is at least the process's arrival time
                    self.current_time = max(self.current_time, process.arrival_time) 
                    
                    print(f"Process {process_index + 1} started (Q{i}) at time {self.current_time}")
                    
                    time_to_execute = min(quantum, process.remaining_time)
                    
                    self.current_time += time_to_execute
                    process.remaining_time -= time_to_execute
                    
                    if process.remaining_time == 0:
                        print(f"Process {process_index + 1} completed at time {self.current_time}")
                    else:
                        print(f"Process {process_index + 1} paused at time {self.current_time}")
                        # Demote process to the next lower queue or back to the current one if it's the lowest
                        next_queue_index = min(i + 1, 2)
                        queues[next_queue_index].append(process)
                        
                    executed = True
                    break # Only execute one process per cycle
            
            if not executed and remaining_processes:
                # If all queues are empty but processes still exist (haven't arrived yet),
                # advance time to the next arrival
                self.current_time = min([p.arrival_time for p in remaining_processes])
            elif not executed and not remaining_processes and not any(queues):
                 # No processes to run and none are waiting, simulation finished
                 break


# --- SchedulerApp GUI Class (from image_b867f9.jpg and image_b86817.png) ---
class SchedulerApp(tk.Tk):
    """A Tkinter GUI application to add processes and compute FCFS results."""
    def __init__(self):
        super().__init__()
        self.title('CPU Scheduling Simulator')
        self.geometry('600x400')
        
        # Data model for processes: each process is a tuple (arrival time, burst time)
        self.processes = [] 
        
        self.setup_ui()

    def setup_ui(self):
        # Frame for entries
        entry_frame = ttk.Frame(self)
        entry_frame.pack(pady=20, fill='x')

        # Arrival Time Entry
        ttk.Label(entry_frame, text="Arrival Time Entry").pack(side='left', padx=(0, 10))
        self.at_entry = ttk.Entry(entry_frame, width=15)
        self.at_entry.pack(side='left')

        # Burst Time Entry
        ttk.Label(entry_frame, text="Burst Time").pack(side='left', padx=(10, 10))
        self.bt_entry = ttk.Entry(entry_frame, width=15)
        self.bt_entry.pack(side='left')

        # Buttons for Adding and Removing
        add_button = ttk.Button(entry_frame, text='Add Process', command=self.add_process)
        add_button.pack(side='left', padx=(10, 0))
        
        remove_button = ttk.Button(entry_frame, text='Remove Last Process', command=self.remove_process)
        remove_button.pack(side='left', padx=(10, 0))

        # Listbox to display processes
        self.listbox = tk.Listbox(self, height=10, width=50, border=0)
        self.listbox.pack(padx=20, pady=(0, 20))
        
        # Compute button
        compute_button = ttk.Button(self, text='Compute FCFS', command=self.compute_fcfs)
        compute_button.pack(pady=(0, 20))

        # Label for displaying results
        self.results_label = ttk.Label(self, text="Results will be shown here...")
        self.results_label.pack(pady=(0, 10))

    def add_process(self):
        at = self.at_entry.get()
        bt = self.bt_entry.get()
        
        if at.isdigit() and bt.isdigit():
            # Store as tuple (AT, BT) for the GUI app's FCFS calculation
            self.processes.append((int(at), int(bt))) 
            
            self.listbox.insert(tk.END, f'Process: AT={at}, BT={bt}')
            
            # Clear entries
            self.at_entry.delete(0, tk.END)
            self.bt_entry.delete(0, tk.END)
            
            self.results_label.config(text="") # Clear previous result
        else:
            self.results_label.config(text="Please enter valid integer values for AT and BT.")

    def remove_process(self):
        if self.processes:
            self.processes.pop()
            self.listbox.delete(tk.END)
            self.results_label.config(text="") # Clear previous result

    # Compute FCFS for the GUI (calculates AWT and ATT)
    def compute_fcfs(self):
        if not self.processes:
            self.results_label.config(text="No processes to schedule.")
            return

        # Sort processes by Arrival Time (AT is the 0-th element in the tuple)
        # sorted_processes is a list of (AT, BT) tuples
        sorted_processes = sorted(self.processes, key=lambda x: x[0]) 
        
        waiting_time = []
        turnaround_time = []
        current_time = 0

        # Compute waiting time and turnaround time
        for at, bt in sorted_processes:
            if current_time < at:
                current_time = at # CPU idles until next arrival

            # Waiting Time (WT) = Start Time - Arrival Time
            wait_time = current_time - at
            waiting_time.append(wait_time)
            
            # Turnaround Time (TAT) = Waiting Time + Burst Time
            tat = wait_time + bt
            turnaround_time.append(tat)
            
            # Update current time (Completion Time)
            current_time += bt 

        # Calculate Averages
        avg_wt = sum(waiting_time) / len(waiting_time)
        avg_tat = sum(turnaround_time) / len(turnaround_time)
        
        # Display results formatted to 2 decimal places
        self.results_label.config(text=f"Average Waiting Time: {avg_wt:.2f}, Average Turnaround Time: {avg_tat:.2f}")


# --- Main Execution Block 
if __name__ == "__main__":
    
    # ----------------------------------------------------
    # Option 1: Run the full CPU Scheduling command-line simulator
    # ----------------------------------------------------
    print("--- CPU Scheduling Command-Line Simulator ---")
    try:
        num_processes = int(input("Enter the number of processes: "))
    except ValueError:
        print("Invalid input. Running with default processes for demonstration.")
        # Use default values if input fails
        num_processes = 3 
        
    processes = []
    
    # Example input for demonstration/testing (can be deleted if using user input)
    # P1: AT=0, ST=5
    # P2: AT=1, ST=3
    # P3: AT=2, ST=8
    
    if num_processes == 0:
        # Prompt user input
        for i in range(num_processes):
            try:
                arrival_time = int(input(f"Enter arrival time for process {i+1}: "))
                service_time = int(input(f"Enter service time for process {i+1}: "))
                processes.append(Process(arrival_time, service_time))
            except ValueError:
                 print("Invalid time input. Using default values for remaining processes.")
                 processes.append(Process(i, 5)) # Fallback default

    if not processes:
        processes = [
            Process(0, 5), 
            Process(1, 3), 
            Process(2, 8)
        ]
        
    scheduler = Scheduler(processes)

    print("\nFCFS:")
    scheduler.run_fcfs()

    # Note: Round Robin in the image is simple list iteration, not a proper queue
    print("\nRound Robin:")
    scheduler.run_round_robin(time_quantum=2)

    print("\nSJF (Simplified Non-Preemptive):")
    scheduler.run_sjf()

    # Note: SRT in the image is non-preemptive (SJF-like)
    print("\nSRT (Non-Preemptive version from image):")
    # Reset remaining times before running SRT
    for p in processes: p.remaining_time = p.service_time 
    scheduler.run_srt() 

    print("\nHRRN:")
    # HRRN does not use remaining_time, so no reset is needed.
    scheduler.run_hrrn()

    print("\nMLFQ (Simplified):")
    # Reset remaining times before running MLFQ
    for p in processes: p.remaining_time = p.service_time
    scheduler.run_mlfq()
    
    print("\n" + "="*50 + "\n")
    
    # ----------------------------------------------------
    # Option 2: Run the Tkinter GUI Application (FCFS only)
    # ----------------------------------------------------
    print("--- FCFS GUI Calculator ---")
    print("Run the Tkinter window to use the FCFS Average Time Calculator.")
    app = SchedulerApp()
    app.mainloop()
