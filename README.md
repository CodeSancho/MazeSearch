# BFS Maze Solver (Python)

This is a simple **Breadth-First Search (BFS)** maze solver written in Python.  
It finds the shortest path from a **start (S)** to a **goal (G)** in a grid-based maze.

---

## Features
- Uses BFS to guarantee the shortest path (if one exists)
- Works on 2D mazes represented as lists of lists
- Supports walls (`#`), open paths (`.`), start (`S`), and goal (`G`)

---

## Example Maze
```python
maze = [
    ['S', '.', '.', '#'],
    ['#', '#', '.', '#'],
    ['.', '.', '.', 'G']
]

start = (0, 0)  # (row, col)
goal = (2, 3)
