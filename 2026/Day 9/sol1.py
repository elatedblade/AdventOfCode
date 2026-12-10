'''
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
'''

def parse(path):
    with open(path, "r") as f:
        grid_str = f.read()

    grid = [list(row) for row in grid_str.splitlines()]

    return grid

grid = parse("input.txt")



'''
  j j j j j
i
i   x
i
i
'''

m = len(grid)
n = len(grid[0])

# directions (top, bottom, left, right) that connect -> shape
shapes = {
    (0, 1): '|',
    (2, 3): '-',
    (1, 3): 'F',
    (1, 2): '7',
    (0, 3): 'L',
    (0, 2): 'J',
}

# - | F 7 J L
changed = True
while changed:
    changed = False
    for i in range(m):
        for j in range(n):

            tblr = [None] * 4

            if grid[i][j] == ".":
                # TOP
                top = grid[i-1][j] if i > 0 else None
                if not top or top in {'J', 'L', '#', '-'}:
                    tblr[0] = "restricted"
                elif top in {'F', '7', '|'}:
                    tblr[0] = "connection"
                else:
                    tblr[0] = "open"

                # BOTTOM
                bottom = grid[i+1][j] if i < m - 1 else None
                if not bottom or bottom in {'F', '-', '7', '#'}:
                    tblr[1] = "restricted"
                elif bottom in {'L', 'J', '|'}:
                    tblr[1] = "connection"
                else:
                    tblr[1] = "open"

                # LEFT
                left = grid[i][j-1] if j > 0 else None
                if not left or left in {'J', '7', '|', '#'}:
                    tblr[2] = "restricted"
                elif left in {'L', 'F', '-',}:
                    tblr[2] = "connection"
                else:
                    tblr[2] = "open"

                # RIGHT
                right = grid[i][j+1] if j < n - 1 else None
                if not right or right in {'F', '#', 'L', '|'}:
                    tblr[3] = "restricted"
                elif right in {'J', '7', '-'}:
                    tblr[3] = "connection"
                else:
                    tblr[3] = "open"

                # deduce: exactly two connections, or exactly two non-restricted sides
                connections = tuple(d for d in range(4) if tblr[d] == "connection")
                possible = tuple(d for d in range(4) if tblr[d] != "restricted")
                if len(connections) == 2:
                    grid[i][j] = shapes[connections]
                    changed = True
                elif len(possible) == 2:
                    grid[i][j] = shapes[possible]
                    changed = True

cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
total = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] in cost:
            total += cost[grid[i][j]] * (1 + i + 1000 * j)

print(total)
