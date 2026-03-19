import heapq

ROWS, COLS = 10, 10

arena = [[0 for _ in range(COLS)] for _ in range(ROWS)]

blocks = [(1,3),(2,3),(3,3),(4,5),(5,5),(6,5),(7,2),(7,3)]
for x, y in blocks:
    arena[x][y] = 1

start = (0, 0)
goal = (9, 9)

def h(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

def find_path(arena, start, goal):
    pq = []
    heapq.heappush(pq, (0, start))

    cost = {start: 0}
    parent = {}

    moves = [(1,0),(-1,0),(0,1),(0,-1)]

    while pq:
        _, curr = heapq.heappop(pq)

        if curr == goal:
            break

        for dx, dy in moves:
            nxt = (curr[0] + dx, curr[1] + dy)

            if 0 <= nxt[0] < ROWS and 0 <= nxt[1] < COLS:
                if arena[nxt[0]][nxt[1]] == 1:
                    continue

                new_cost = cost[curr] + 1

                if nxt not in cost or new_cost < cost[nxt]:
                    cost[nxt] = new_cost
                    priority = new_cost + h(nxt, goal)
                    heapq.heappush(pq, (priority, nxt))
                    parent[nxt] = curr

    path = []
    node = goal

    while node in parent or node == start:
        path.append(node)
        if node == start:
            break
        node = parent[node]

    return path[::-1]


route = find_path(arena, start, goal)

for i in range(ROWS):
    for j in range(COLS):
        if (i, j) == start:
            print("S", end=" ")
        elif (i, j) == goal:
            print("G", end=" ")
        elif (i, j) in route:
            print("*", end=" ")
        elif arena[i][j] == 1:
            print("#", end=" ")
        else:
            print(".", end=" ")
    print()