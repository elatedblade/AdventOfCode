import functools

'''
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''


# recursive funciton
@functools.cache
def find(x):
    rule = instructions[x]
    kind = rule[0]
    
    if kind == "at":
        return (rule[1], rule[2])
    
    elif kind == "from":
        _, dx, dy, ref = rule
        rx, ry = find(ref)
        return (rx + dx, ry + dy)
    
    elif kind == "between":
        _, a, b = rule
        ax, ay = find(a)
        bx, by = find(b)
        return ((ax+bx) // 2, (ay + by) // 2)

with open("input.txt", "r") as f:
    data = f.read().splitlines()
    
instructions = {}

for rule in data:
    
    
    key, rest = rule.split(" is ")
    
    if rest.startswith("at "):
        x, y = rest[3:].split(",")
        instructions[key] = ("at", int(x), int(y))

    elif " from " in rest:
        offset, ref = rest.split(" from ")
        dx, dy = offset.split(",")
        instructions[key] = ("from", int(dx), int(dy), ref)
        
    elif "between " in rest:
        a, b = rest[8:].split(" and ")
        instructions[key] = ("between", a, b)
        
        
print("Shovel is at", find("SHOVEL"))
    
