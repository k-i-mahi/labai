# AI Search Algorithms in Python
# Includes:
# 1. Breadth First Search (BFS)
# 2. Depth First Search (DFS)
# 3. Uniform Cost Search (UCS)
# 4. Greedy Best First Search
# 5. A* Search
# 6. Bidirectional Search

from collections import deque
import heapq


# -----------------------------------------
# Example Graph
# graph[node] = [(neighbor, cost), ...]
# -----------------------------------------
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 1)],
    'E': [('G', 2)],
    'F': [('G', 5)],
    'G': []
}

# Heuristic values for A*
heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 1,
    'F': 3,
    'G': 0
}


# -----------------------------------------
# 1. Breadth First Search
# -----------------------------------------
def bfs(start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor, _ in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None


# -----------------------------------------
# 2. Depth First Search
# -----------------------------------------
def dfs(start, goal):
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor, _ in reversed(graph[node]):
                new_path = list(path)
                new_path.append(neighbor)
                stack.append(new_path)

    return None


# -----------------------------------------
# 3. Uniform Cost Search
# -----------------------------------------
def ucs(start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbor, edge_cost in graph[node]:
                heapq.heappush(
                    pq,
                    (cost + edge_cost, neighbor, path + [neighbor])
                )

    return None


# -----------------------------------------
# 4. Greedy Best First Search
# -----------------------------------------
def greedy_search(start, goal):
    pq = [(heuristic[start], start, [start])]
    visited = set()

    while pq:
        _, node, path = heapq.heappop(pq)

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor, _ in graph[node]:
                heapq.heappush(
                    pq,
                    (heuristic[neighbor], neighbor, path + [neighbor])
                )

    return None


# -----------------------------------------
# 5. A* Search
# -----------------------------------------
def a_star(start, goal):
    pq = [(heuristic[start], 0, start, [start])]
    visited = set()

    while pq:
        f, g, node, path = heapq.heappop(pq)

        if node == goal:
            return path, g

        if node not in visited:
            visited.add(node)

            for neighbor, cost in graph[node]:
                new_g = g + cost
                new_f = new_g + heuristic[neighbor]

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor, path + [neighbor])
                )

    return None


# -----------------------------------------
# 6. Bidirectional Search
# -----------------------------------------
def bidirectional_search(start, goal):
    if start == goal:
        return [start]

    front_queue = deque([[start]])
    back_queue = deque([[goal]])

    front_visited = {start: [start]}
    back_visited = {goal: [goal]}

    while front_queue and back_queue:

        # Forward step
        path = front_queue.popleft()
        node = path[-1]

        for neighbor, _ in graph[node]:
            if neighbor not in front_visited:
                new_path = path + [neighbor]
                front_visited[neighbor] = new_path
                front_queue.append(new_path)

                if neighbor in back_visited:
                    return (
                        new_path[:-1] +
                        back_visited[neighbor][::-1]
                    )

        # Backward step
        path = back_queue.popleft()
        node = path[-1]

        for parent in graph:
            for neighbor, _ in graph[parent]:
                if neighbor == node and parent not in back_visited:
                    new_path = path + [parent]
                    back_visited[parent] = new_path
                    back_queue.append(new_path)

                    if parent in front_visited:
                        return (
                            front_visited[parent][:-1] +
                            new_path[::-1]
                        )

    return None


# -----------------------------------------
# Driver Code
# -----------------------------------------
start = 'A'
goal = 'G'

print("BFS:", bfs(start, goal))
print("DFS:", dfs(start, goal))
print("UCS:", ucs(start, goal))
print("Greedy:", greedy_search(start, goal))
print("A*:", a_star(start, goal))
print("Bidirectional:", bidirectional_search(start, goal))