from fractions import Fraction

'''
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B

Idea: every line is a linear equation about positions. x and y are independent,
so solve each axis separately:

    K is at X,Y           ->  K           = X
    K is +dx,+dy from R   ->  K - R       = dx
    K is between A and B  ->  2K - A - B  = 0

Names can be defined several times, some names are never defined, and some
points can only be pinned down by combining many lines at once. So instead of
following chains, put every equation into one system and solve it with
Gaussian elimination. A name is "known" when its equation ends up with no
other unknowns in it.
'''


def parse(path):
    """Turn each line into (name -> coefficient) and constants for x and y."""
    equations = []
    for line in open(path).read().splitlines():
        if not line:
            continue
        key, rest = line.split(" is ")

        if rest.startswith("at "):
            x, y = map(int, rest[3:].split(","))
            equations.append(({key: 1}, x, y))

        elif " from " in rest:
            offset, ref = rest.split(" from ")
            dx, dy = map(int, offset.split(","))
            equations.append(({key: 1, ref: -1}, dx, dy))

        elif rest.startswith("between "):
            a, b = rest[8:].split(" and ")
            coeffs = {key: 2}
            coeffs[a] = coeffs.get(a, 0) - 1
            coeffs[b] = coeffs.get(b, 0) - 1
            equations.append((coeffs, 0, 0))

    return equations


def eliminate(row, rhs, var, pivot_row, pivot_rhs):
    """row -= row[var] * pivot_row   (pivot_row has coefficient 1 on var)."""
    f = row[var]
    for name, c in pivot_row.items():
        new = row.get(name, 0) - f * c
        if new:
            row[name] = new
        else:
            row.pop(name, None)
    return rhs - f * pivot_rhs


def solve(equations, axis):
    """Gaussian elimination on one axis. Returns {name: value} for determined names."""
    pivots = {}  # var -> (row, rhs), row has coefficient 1 on var

    for coeffs, *consts in equations:
        row = {n: Fraction(c) for n, c in coeffs.items() if c}
        rhs = Fraction(consts[axis])

        # cancel every variable that already has its own pivot row
        for var in [v for v in row if v in pivots]:
            if var in row:
                rhs = eliminate(row, rhs, var, *pivots[var])

        if not row:
            if rhs:
                raise ValueError("input is inconsistent")
            continue  # nothing new

        # this row becomes the pivot for one of its variables
        var = min(row)
        f = row[var]
        row = {n: c / f for n, c in row.items()}
        rhs /= f

        # keep older pivot rows free of this variable
        for other, (orow, orhs) in pivots.items():
            if var in orow:
                pivots[other] = (orow, eliminate(orow, orhs, var, row, rhs))
        pivots[var] = (row, rhs)

    return {var: rhs for var, (row, rhs) in pivots.items() if len(row) == 1}


equations = parse("input.txt")
xs = solve(equations, 0)
ys = solve(equations, 1)


def find(name):
    if name in xs and name in ys:
        return (int(xs[name]), int(ys[name]))
    return None  # not determined by the input


print("SHOVEL is at", find("SHOVEL"))
print("X is at", find("X"))
