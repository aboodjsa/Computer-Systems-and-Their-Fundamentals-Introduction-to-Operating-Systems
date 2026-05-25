"""
Verification script for the Simple OS Task Manager checkpoint.
This script confirms CPU scheduling, memory replacement, and disk scheduling calculations.
"""

from collections import deque


def print_title(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ------------------------------------------------------------
# Part 1: CPU Scheduling
# ------------------------------------------------------------

def fcfs_scheduling(processes):
    time = 0
    gantt = []
    results = {}

    for process in sorted(processes, key=lambda p: p["arrival"]):
        if time < process["arrival"]:
            time = process["arrival"]

        start = time
        completion = start + process["burst"]
        waiting = start - process["arrival"]
        turnaround = completion - process["arrival"]

        gantt.append((process["id"], start, completion))
        results[process["id"]] = {
            "start": start,
            "completion": completion,
            "waiting": waiting,
            "turnaround": turnaround,
        }

        time = completion

    return gantt, results


def round_robin_scheduling(processes, quantum):
    time = 0
    processes = sorted(processes, key=lambda p: p["arrival"])
    remaining = {p["id"]: p["burst"] for p in processes}
    arrival = {p["id"]: p["arrival"] for p in processes}
    burst = {p["id"]: p["burst"] for p in processes}
    completion = {}
    gantt = []
    ready_queue = deque()
    index = 0

    while index < len(processes) and processes[index]["arrival"] <= time:
        ready_queue.append(processes[index]["id"])
        index += 1

    while ready_queue or index < len(processes):
        if not ready_queue:
            time = processes[index]["arrival"]
            ready_queue.append(processes[index]["id"])
            index += 1

        current = ready_queue.popleft()
        run_time = min(quantum, remaining[current])
        start = time
        time += run_time
        remaining[current] -= run_time
        gantt.append((current, start, time))

        while index < len(processes) and processes[index]["arrival"] <= time:
            ready_queue.append(processes[index]["id"])
            index += 1

        if remaining[current] > 0:
            ready_queue.append(current)
        else:
            completion[current] = time

    results = {}
    for pid in completion:
        waiting = completion[pid] - arrival[pid] - burst[pid]
        turnaround = completion[pid] - arrival[pid]
        results[pid] = {
            "completion": completion[pid],
            "waiting": waiting,
            "turnaround": turnaround,
        }

    return gantt, results


def print_gantt(gantt):
    for pid, start, end in gantt:
        print(f"{start} -- {pid} -- {end}")


def average_waiting_time(results):
    return sum(info["waiting"] for info in results.values()) / len(results)


# ------------------------------------------------------------
# Part 3: Page Replacement
# ------------------------------------------------------------

def fifo_page_replacement(reference_string, frame_count):
    frames = []
    queue = deque()
    faults = 0
    trace = []

    for page in reference_string:
        fault = False

        if page not in frames:
            fault = True
            faults += 1

            if len(frames) < frame_count:
                frames.append(page)
                queue.append(page)
            else:
                removed = queue.popleft()
                frames[frames.index(removed)] = page
                queue.append(page)

        trace.append((page, frames.copy(), fault))

    return faults, trace


def lru_page_replacement(reference_string, frame_count):
    frames = []
    last_used = {}
    faults = 0
    trace = []

    for time, page in enumerate(reference_string):
        fault = False

        if page not in frames:
            fault = True
            faults += 1

            if len(frames) < frame_count:
                frames.append(page)
            else:
                lru_page = min(frames, key=lambda p: last_used[p])
                frames[frames.index(lru_page)] = page

        last_used[page] = time
        trace.append((page, frames.copy(), fault))

    return faults, trace


def print_page_trace(trace):
    for page, frames, fault in trace:
        status = "Fault" if fault else "Hit"
        print(f"Reference {page}: Frames = {frames} -> {status}")


# ------------------------------------------------------------
# Part 4: Disk Scheduling
# ------------------------------------------------------------

def fcfs_disk_scheduling(head, requests):
    order = [head] + requests
    movement = sum(abs(order[i] - order[i - 1]) for i in range(1, len(order)))
    return order, movement


def sstf_disk_scheduling(head, requests):
    current = head
    pending = requests.copy()
    order = [head]
    movement = 0

    while pending:
        closest = min(pending, key=lambda request: abs(request - current))
        movement += abs(closest - current)
        current = closest
        order.append(current)
        pending.remove(closest)

    return order, movement


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

if __name__ == "__main__":
    processes = [
        {"id": "P1", "arrival": 0, "burst": 5},
        {"id": "P2", "arrival": 1, "burst": 3},
        {"id": "P3", "arrival": 2, "burst": 1},
    ]

    print_title("PART 1: FCFS CPU Scheduling")
    fcfs_gantt, fcfs_results = fcfs_scheduling(processes)
    print("Gantt Chart:")
    print_gantt(fcfs_gantt)
    print("Results:", fcfs_results)
    print(f"Average Waiting Time: {average_waiting_time(fcfs_results):.2f} ms")

    print_title("PART 1: Round Robin CPU Scheduling, Quantum = 2")
    rr_gantt, rr_results = round_robin_scheduling(processes, quantum=2)
    print("Gantt Chart:")
    print_gantt(rr_gantt)
    print("Results:", rr_results)
    print(f"Average Waiting Time: {average_waiting_time(rr_results):.2f} ms")

    print_title("PART 2: Synchronization")
    print("Without synchronization, P1 and P2 may overwrite each other's counter updates.")
    print("A mutex ensures only one process updates the counter at a time.")

    print_title("PART 3: FIFO Page Replacement")
    reference_string = [1, 2, 3, 2, 4, 1, 5]
    fifo_faults, fifo_trace = fifo_page_replacement(reference_string, frame_count=3)
    print_page_trace(fifo_trace)
    print(f"FIFO Page Faults: {fifo_faults}")

    print_title("PART 3: LRU Page Replacement")
    lru_faults, lru_trace = lru_page_replacement(reference_string, frame_count=3)
    print_page_trace(lru_trace)
    print(f"LRU Page Faults: {lru_faults}")

    print_title("PART 4: FCFS Disk Scheduling")
    head = 53
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    fcfs_order, fcfs_movement = fcfs_disk_scheduling(head, requests)
    print("Order:", " -> ".join(map(str, fcfs_order)))
    print(f"Total Head Movement: {fcfs_movement} tracks")

    print_title("PART 4: SSTF Disk Scheduling")
    sstf_order, sstf_movement = sstf_disk_scheduling(head, requests)
    print("Order:", " -> ".join(map(str, sstf_order)))
    print(f"Total Head Movement: {sstf_movement} tracks")

    improvement = ((fcfs_movement - sstf_movement) / fcfs_movement) * 100
    print(f"SSTF Improvement Over FCFS: {improvement:.2f}%")
