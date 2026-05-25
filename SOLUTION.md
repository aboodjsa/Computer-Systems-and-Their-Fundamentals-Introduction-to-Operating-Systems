# Designing a Simple OS Task Manager

## Introduction

This checkpoint simulates how an operating system manages multiple tasks. It covers CPU scheduling, process synchronization, memory management, and disk scheduling. The goal is to understand how an operating system decides which process runs, how shared resources are protected, how memory pages are replaced, and how disk requests are optimized.

---

# Part 1: Process Scheduling

## Given Processes

| Process | Arrival Time | Burst Time |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |

---

## FCFS Scheduling

FCFS means First Come First Served. Processes are executed according to their arrival time.

### FCFS Gantt Chart

```text
0        5        8    9
|   P1   |   P2   | P3 |
```

### FCFS Waiting Time

| Process | Start Time | Arrival Time | Waiting Time |
|---|---:|---:|---:|
| P1 | 0 | 0 | 0 |
| P2 | 5 | 1 | 4 |
| P3 | 8 | 2 | 6 |

Average waiting time:

```text
(0 + 4 + 6) / 3 = 3.33 ms
```

### FCFS Turnaround Time

Turnaround Time = Completion Time - Arrival Time

| Process | Completion Time | Arrival Time | Turnaround Time |
|---|---:|---:|---:|
| P1 | 5 | 0 | 5 |
| P2 | 8 | 1 | 7 |
| P3 | 9 | 2 | 7 |

---

## Round Robin Scheduling

Quantum = 2

Round Robin gives each process a fixed time slice. If a process is not finished, it goes back to the ready queue.

### Round Robin Gantt Chart

```text
0    2    4    5    7    8    9
| P1 | P2 | P3 | P1 | P2 | P1 |
```

### Round Robin Completion Times

| Process | Completion Time |
|---|---:|
| P1 | 9 |
| P2 | 8 |
| P3 | 5 |

### Round Robin Waiting Time

Waiting Time = Completion Time - Arrival Time - Burst Time

| Process | Calculation | Waiting Time |
|---|---|---:|
| P1 | 9 - 0 - 5 | 4 |
| P2 | 8 - 1 - 3 | 4 |
| P3 | 5 - 2 - 1 | 2 |

Average waiting time:

```text
(4 + 4 + 2) / 3 = 3.33 ms
```

### Which Algorithm Is More Responsive?

Round Robin is more responsive because every process receives CPU time in small turns. In FCFS, P3 must wait until P1 and P2 finish, even though P3 has only one unit of burst time. In Round Robin, P3 finishes earlier, making the system feel more interactive and fair.

---

# Part 2: Process Synchronization

## Scenario

Two processes, P1 and P2, access a shared variable called `counter`. Each process increments the counter 100 times.

Expected result:

```text
counter = 200
```

## What Could Go Wrong Without Synchronization?

Without synchronization, a race condition can happen. For example, P1 and P2 may both read the same counter value at the same time. Then both increment it and write back the same result. This causes one update to be lost.

Because of this, the final value may be less than 200.

## Suggested Synchronization Mechanism

A mutex can be used to enforce mutual exclusion. This means only one process can access the critical section at a time.

## Mutex Pseudocode

```text
counter = 0
mutex = unlocked

Process P1:
repeat 100 times:
    lock(mutex)
    counter = counter + 1
    unlock(mutex)

Process P2:
repeat 100 times:
    lock(mutex)
    counter = counter + 1
    unlock(mutex)
```

The critical section is the part where the counter is updated. The mutex protects it so both processes cannot change it at the same time.

---

# Part 3: Memory Management

## Given Data

Page reference string:

```text
1, 2, 3, 2, 4, 1, 5
```

Number of page frames:

```text
3
```

---

## FIFO Page Replacement

FIFO means First In First Out. The oldest page in memory is replaced first.

| Reference | Frames | Page Fault |
|---|---|---|
| 1 | 1 | Yes |
| 2 | 1, 2 | Yes |
| 3 | 1, 2, 3 | Yes |
| 2 | 1, 2, 3 | No |
| 4 | 2, 3, 4 | Yes |
| 1 | 3, 4, 1 | Yes |
| 5 | 4, 1, 5 | Yes |

Total FIFO page faults:

```text
6
```

---

## LRU Page Replacement

LRU means Least Recently Used. The page that has not been used for the longest time is replaced.

| Reference | Frames | Page Fault |
|---|---|---|
| 1 | 1 | Yes |
| 2 | 1, 2 | Yes |
| 3 | 1, 2, 3 | Yes |
| 2 | 1, 2, 3 | No |
| 4 | 2, 3, 4 | Yes |
| 1 | 2, 4, 1 | Yes |
| 5 | 4, 1, 5 | Yes |

Total LRU page faults:

```text
6
```

## Comparison

For this page reference string, FIFO and LRU both produce 6 page faults. In this specific case, neither performs better. However, LRU is usually better in real systems because it uses recent access history to make smarter replacement decisions.

---

# Part 4: Disk Scheduling

## Given Data

Initial disk head position:

```text
53
```

Pending requests:

```text
98, 183, 37, 122, 14, 124, 65, 67
```

---

## FCFS Disk Scheduling

FCFS serves requests in the order they arrive.

Order:

```text
53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67
```

Head movement:

```text
|53 - 98| = 45
|98 - 183| = 85
|183 - 37| = 146
|37 - 122| = 85
|122 - 14| = 108
|14 - 124| = 110
|124 - 65| = 59
|65 - 67| = 2
```

Total head movement:

```text
45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640 tracks
```

---

## SSTF Disk Scheduling

SSTF means Shortest Seek Time First. It always chooses the closest request to the current disk head position.

Order:

```text
53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183
```

Head movement:

```text
|53 - 65| = 12
|65 - 67| = 2
|67 - 37| = 30
|37 - 14| = 23
|14 - 98| = 84
|98 - 122| = 24
|122 - 124| = 2
|124 - 183| = 59
```

Total head movement:

```text
12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236 tracks
```

---

## Disk Scheduling Conclusion

SSTF is more efficient because it has a much lower total head movement.

| Algorithm | Total Head Movement |
|---|---:|
| FCFS | 640 tracks |
| SSTF | 236 tracks |

Efficiency improvement:

```text
((640 - 236) / 640) × 100 = 63.13%
```

SSTF reduces seek time by selecting the nearest request each time. However, one drawback is that far requests may suffer starvation if closer requests keep arriving.

---

# Final Conclusion

This checkpoint demonstrates important operating system fundamentals. FCFS is simple but less responsive than Round Robin. Mutex synchronization prevents race conditions when processes share data. FIFO and LRU page replacement both produced the same number of page faults for the given reference string, although LRU is generally smarter in practice. For disk scheduling, SSTF was more efficient than FCFS because it greatly reduced total head movement.
