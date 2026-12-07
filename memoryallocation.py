"""
Memory Allocation Simulator
---------------------------
A simple Tkinter application that shows how First Fit, Best Fit and
Worst Fit memory allocation algorithms assign memory blocks to processes.

Mini Project - Operating System, Semester V
Department of Information Technology, COET Akola (2026-27)

Note: This is an educational simulation. Each memory block is given to
at most one process during a simulation.
"""

import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------------------------------------------------
# Data (stored in simple Python lists)
# ---------------------------------------------------------------
memory_blocks = []   # sizes of memory blocks in KB
processes = []       # sizes of processes in KB


# ---------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------
def parse_sizes(text):
    """Convert '100,500,200' into [100, 500, 200].
    Raises ValueError if any value is not a positive integer."""
    parts = [p.strip() for p in text.split(",") if p.strip()]
    if not parts:
        raise ValueError("empty input")

    values = []
    for p in parts:
        if not p.isdigit() or int(p) <= 0:
            raise ValueError("invalid value: " + p)
        values.append(int(p))
    return values


def allocate(blocks, procs, algorithm):
    """Apply the selected algorithm.

    Returns a list of tuples:
    (process name, process size, block name or '-', status)
    """
    remaining = blocks[:]            # copy, so the original list is not changed
    used = [False] * len(blocks)     # a block can be given to only one process
    results = []

    for p_index, size in enumerate(procs):
        # Free blocks that are large enough for this process
        candidates = [
            i for i in range(len(remaining))
            if not used[i] and remaining[i] >= size
        ]

        chosen = None
        if candidates:
            if algorithm == "First Fit":
                chosen = candidates[0]
            elif algorithm == "Best Fit":
                chosen = min(candidates, key=lambda i: remaining[i])
            elif algorithm == "Worst Fit":
                chosen = max(candidates, key=lambda i: remaining[i])

        p_name = "P" + str(p_index + 1)
        if chosen is not None:
            remaining[chosen] -= size
            used[chosen] = True
            results.append((p_name, size, "B" + str(chosen + 1), "Allocated"))
        else:
            results.append((p_name, size, "-", "Not Allocated"))

    return results


# ---------------------------------------------------------------
# GUI functions
# ---------------------------------------------------------------
def refresh_tables():
    """Redraw the memory block table and the process table."""
    for row in memory_table.get_children():
        memory_table.delete(row)
    for row in process_table.get_children():
        process_table.delete(row)

    for i, size in enumerate(memory_blocks):
        memory_table.insert("", "end", values=("B" + str(i + 1), size))
    for i, size in enumerate(processes):
        process_table.insert("", "end", values=("P" + str(i + 1), size))


def clear_results():
    for row in result_table.get_children():
        result_table.delete(row)


def add_memory():
    try:
        sizes = parse_sizes(memory_entry.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter positive whole numbers separated by commas.\n"
            "Example: 100,500,200,300",
        )
        return

    memory_blocks.extend(sizes)
    memory_entry.delete(0, tk.END)
    clear_results()
    refresh_tables()


def add_process():
    try:
        sizes = parse_sizes(process_entry.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter positive whole numbers separated by commas.\n"
            "Example: 150,90,250",
        )
        return

    processes.extend(sizes)
    process_entry.delete(0, tk.END)
    clear_results()
    refresh_tables()


def run_simulation():
    if not memory_blocks or not processes:
        messagebox.showwarning(
            "Missing Data",
            "Please add memory blocks and processes before running the simulation.",
        )
        return

    algorithm = algo_box.get()
    results = allocate(memory_blocks, processes, algorithm)

    clear_results()
    for p_name, size, block, status in results:
        result_table.insert("", "end", values=(p_name, size, block, status))


def clear_all():
    memory_blocks.clear()
    processes.clear()
    memory_entry.delete(0, tk.END)
    process_entry.delete(0, tk.END)
    algo_box.current(0)
    clear_results()
    refresh_tables()


# ---------------------------------------------------------------
# Main window
# ---------------------------------------------------------------
root = tk.Tk()
root.title("Memory Allocation Simulator")
root.geometry("820x640")
root.minsize(760, 600)

title = tk.Label(
    root, text="Memory Allocation Simulator",
    font=("Arial", 20, "bold"), fg="#1a237e",
)
title.pack(pady=(12, 8))

# Frame that holds the two input boxes side by side
top_frame = tk.Frame(root)
top_frame.pack(padx=15, pady=5)

# ----- Memory Blocks box -----
memory_frame = tk.LabelFrame(top_frame, text="Memory Blocks",
                             font=("Arial", 10, "bold"), padx=10, pady=8)
memory_frame.grid(row=0, column=0, padx=10, sticky="n")

tk.Label(memory_frame, text="Block Size (KB):").pack()
memory_entry = tk.Entry(memory_frame, width=30)
memory_entry.pack(pady=4)
tk.Button(memory_frame, text="Add Memory", command=add_memory,
          bg="#1565c0", fg="white", width=14).pack(pady=4)
tk.Label(memory_frame, text="Example: 100,500,200,300",
         font=("Arial", 8)).pack()

memory_table = ttk.Treeview(memory_frame, columns=("block", "size"),
                            show="headings", height=6)
memory_table.heading("block", text="Block")
memory_table.heading("size", text="Size (KB)")
memory_table.column("block", width=110, anchor="center")
memory_table.column("size", width=110, anchor="center")
memory_table.pack(pady=6)

# ----- Processes box -----
process_frame = tk.LabelFrame(top_frame, text="Processes",
                              font=("Arial", 10, "bold"), padx=10, pady=8)
process_frame.grid(row=0, column=1, padx=10, sticky="n")

tk.Label(process_frame, text="Process Size (KB):").pack()
process_entry = tk.Entry(process_frame, width=30)
process_entry.pack(pady=4)
tk.Button(process_frame, text="Add Process", command=add_process,
          bg="#1565c0", fg="white", width=14).pack(pady=4)
tk.Label(process_frame, text="Example: 150,90,250",
         font=("Arial", 8)).pack()

process_table = ttk.Treeview(process_frame, columns=("process", "size"),
                             show="headings", height=6)
process_table.heading("process", text="Process")
process_table.heading("size", text="Size (KB)")
process_table.column("process", width=110, anchor="center")
process_table.column("size", width=110, anchor="center")
process_table.pack(pady=6)

# ----- Algorithm selection and buttons -----
control_frame = tk.Frame(root)
control_frame.pack(pady=10)

tk.Label(control_frame, text="Select Algorithm:",
         font=("Arial", 10, "bold")).grid(row=0, column=0, padx=6)

algo_box = ttk.Combobox(control_frame,
                        values=["First Fit", "Best Fit", "Worst Fit"],
                        state="readonly", width=12)
algo_box.current(0)
algo_box.grid(row=0, column=1, padx=6)

tk.Button(control_frame, text="Run Simulation", command=run_simulation,
          bg="#2e7d32", fg="white", font=("Arial", 10, "bold"),
          width=15).grid(row=0, column=2, padx=6)

tk.Button(control_frame, text="Clear All", command=clear_all,
          bg="#c62828", fg="white", font=("Arial", 10, "bold"),
          width=10).grid(row=0, column=3, padx=6)

# ----- Results table -----
result_frame = tk.LabelFrame(root, text="Results",
                             font=("Arial", 10, "bold"), padx=8, pady=6)
result_frame.pack(fill="both", expand=True, padx=15, pady=(0, 12))

result_table = ttk.Treeview(
    result_frame,
    columns=("process", "size", "block", "status"),
    show="headings", height=6,
)
for col, text in [("process", "Process"), ("size", "Size (KB)"),
                  ("block", "Memory Block"), ("status", "Status")]:
    result_table.heading(col, text=text)
    result_table.column(col, anchor="center", width=150)
result_table.pack(fill="both", expand=True)

root.mainloop()
