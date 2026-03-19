#  Shortest Path Finder using Dijkstra Algorithm

This project implements **Dijkstra’s Algorithm** to compute the shortest route between cities based on given distances.

---

#  Overview

A set of cities is connected using weighted edges (distances).
The goal is to determine the **minimum distance path** between a source and a destination.

---

#  Key Concepts

* Graph representation (Adjacency list)
* Priority queue for efficient selection
* Distance relaxation technique
* Path reconstruction

---

#  How it Works

1. Assign distance = 0 for source, ∞ for others
2. Pick the node with smallest distance
3. Update distances of neighboring nodes
4. Repeat until destination is reached
5. Reconstruct the path

---

#  Example Run

```bash
From: Delhi
To: Chennai
```

```bash
Route found: Delhi -> Hyderabad -> Chennai
Minimum distance: 1880 km
```

---

# Applications

* Navigation systems
* Network routing
* Transportation planning
* Logistics optimization

---

#  Run the Program

```bash
python dijkstra.py
```

---

#  Files

* `dijkstra.py` → Implementation of algorithm

---

#  Conclusion

Dijkstra’s Algorithm guarantees the shortest path in weighted graphs and is widely used in real-world routing problems.

---
