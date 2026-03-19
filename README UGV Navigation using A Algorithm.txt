#  UGV Navigation using A* Algorithm

This project demonstrates how a **UGV (Unmanned Ground Vehicle)** can find the shortest path in a grid while avoiding obstacles using the A* algorithm.

---

#  Overview

The environment is represented as a grid where:

* Some cells are blocked (obstacles)
* The vehicle must move from start to goal efficiently

---

#  Grid Representation

* `.` → Free space
* `#` → Obstacle
* `S` → Start position
* `G` → Goal position
* `*` → Path followed

---

# Algorithm Used

## A* Search Algorithm

A* calculates the best path using:

* **g(n):** Distance from start
* **h(n):** Estimated distance to goal (Manhattan distance)
* **f(n) = g(n) + h(n)**

---

#  How it Works

1. Start from initial position
2. Explore neighboring cells
3. Avoid blocked cells
4. Select path with minimum cost
5. Continue until goal is reached

---

#  Sample Output

```
S . . . . . . . . .
. . . # . . . . . .
. . . # . . . . . .
. . . # . . . . . .
. . . . . # . . . .
. . . . . # . . . .
. . . . . # . . . .
. . # # . . . . . .
. . . . . . . . . .
. . . . . . . . . G
```

---

#  Applications

* Autonomous robots
* Pathfinding in games
* Drone navigation
* Smart mobility systems

---

#  Run the Program

```bash
python astar_grid.py
```

---

#  Files

* `astar_grid.py` → A* pathfinding implementation

---

# Conclusion

The A* algorithm provides an efficient way to navigate through environments with obstacles and is widely used in robotics and AI systems.

---
