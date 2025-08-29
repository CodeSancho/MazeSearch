
from collections import deque

maze = [
    ['S', '.', '.', '#'],
    ['#', '#', '.', '#'],
    ['.', '.', '.', 'G']
]


def find_char(grid, ch):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == ch:
                return (r, c)
    return None

def neighbors(pos, grid):
    r, c = pos
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]  
    for dr, dc in dirs:
        nr, nc = r+dr, c+dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            if grid[nr][nc] != '#':
                yield (nr, nc)

def reconstruct_path(parent, end):
    path = []
    cur = end
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    return path

# BFS search
def bfs(grid):
    start = find_char(grid, 'S')
    goal = find_char(grid, 'G')
    if not start or not goal:
        return None, [], 0

    q = deque([start])
    visited = set([start])
    parent = {start: None}
    visited_order = []  # to record visitation order

    while q:
        node = q.popleft()
        visited_order.append(node)
        if node == goal:
            path = reconstruct_path(parent, goal)
            return path, visited_order, len(visited_order)

        for nb in neighbors(node, grid):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = node
                q.append(nb)

    return None, visited_order, len(visited_order)


def mark_path(grid, path):
    g = [row[:] for row in grid]
    for r,c in path:
        if g[r][c] not in ('S','G'):
            g[r][c] = '*'
    return g

def print_grid(grid):
    for row in grid:
        print("".join(row))

if __name__ == "__main__":
    path, visited_order, visited_count = bfs(maze)
    if path:
        print("Path found (row,col):", path)
        print("Number of nodes visited:", visited_count)
        print("Visited order (first 15 shown):", visited_order[:20])
        print("\nMaze with path marked (*):")
        print_grid(mark_path(maze, path))
    else:
        print("No path found.")
        print("Nodes visited:", visited_count)
