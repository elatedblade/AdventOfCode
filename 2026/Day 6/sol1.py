from collections import defaultdict, deque
from math import sqrt

class Graph:
    def __init__(self):
        self.edges = defaultdict(set)
        
    def add_edge(self, u, v):
        self.edges[u].add(v)
        self.edges[v].add(u)
        
    def distance(self, u, v):
        dist = {u: 0}
        q = deque()
        q.append(u)
        while q:
            current = q.popleft()
            for nbr in self.edges[current]:
                if nbr in dist:
                    continue
                dist[nbr] = dist[current] + 1
                if nbr == v:
                    return dist[nbr]
                q.append(nbr)

with open('input.txt', 'r') as f:
    graph = Graph()
    
    
    
    for line in f.readlines():
        left, right = line.strip().split('-')
        u = int(left)
        vs = [int(z) for z in right.split(',')]
        for v in vs:
            graph.add_edge(u, v)



corners = []
for vertex in graph.edges:
    if len(graph.edges[vertex]) == 2:
        corners.append(vertex)
        

sq_width = int(sqrt(len(graph.edges))) - 1

for vertex in graph.edges:
    if all(graph.distance(vertex, corner) == sq_width for corner in corners):
        print(vertex)
        break