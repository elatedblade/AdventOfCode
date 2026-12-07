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

x1, y1 = 47, 30
x2, y2, = 29, 59
x3, y3 = 56, 35


for corner in corners:
    if graph.distance(corner, 1) < graph.distance(corner, 3) and graph.distance(corner, 1) < graph.distance(corner, 2):
        bottom_left = corner
    if graph.distance(corner, 2) < graph.distance(corner, 3) and graph.distance(corner, 2) < graph.distance(corner, 1):
        top_left = corner

remaining_corners = set(corners)
remaining_corners.remove(top_left)
remaining_corners.remove(bottom_left)


for corner in remaining_corners:
    if graph.distance(corner, 1) < graph.distance(corner, 2):
        bottom_right = corner
    else:
        top_right = corner
        

dtl2 = graph.distance(top_left, 2)
dbl2 = graph.distance(bottom_left, 2)
width = (dtl2 + dbl2 - sq_width)//2
tlx = x2 - width
tly = y2 + (dtl2 - width)
blx = tlx
bly = tly - sq_width
trx = tlx + sq_width
tr_y = tly
brx = trx
bry = bly

dtl2026 = graph.distance(top_left, 2026)
dbl2026 = graph.distance(bottom_left, 2026)
dtr2026 = graph.distance(top_right, 2026)
dbr2026 = graph.distance(bottom_right, 2026)

for x in range(tlx, tlx+sq_width+1):
    for y in range(tly-sq_width, tly+1):
        if abs(x-tlx) + abs(y-tly) != dtl2026:
            continue
        if abs(x-blx) + abs(y-bly) != dbl2026:
            continue
        if abs(x-trx) + abs(y-tr_y) != dtr2026:
            continue
        if abs(x-brx) + abs(y-bry) != dbr2026:
            continue
        print(f'{x},{y}')