from collections import deque
import heapq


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

def bfs(st,ed):
    queue=deque([[st]])
    vis=set()
    while queue:
        
        path=queue.pop_left()
        node=path[-1]
        if node==ed:
            return path
        if node not in vis:
            vis.add(node)
            for nei,_ in graph[node]:
                new_path=list(path)
                new_path.append(nei)
                queue.append(new_path)
    return None