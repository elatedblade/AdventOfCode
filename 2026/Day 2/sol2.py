from collections import Counter

with open('input.txt', 'r') as file:
    instructions = file.read()

steps = 0
penalty = 0


counts = Counter(instructions)
print("Counts of each instruction:", counts)

# Red Waypoint
if counts["r"] > 0:
    steps += counts["r"] * 6
    

# Violet Waypoint
if counts["v"] > 0:
    steps += 5 - penalty
    steps += (counts["v"] - 1) * 6
else:
    penalty += 1

# Blue Waypoint
if counts["b"] > 0:
    steps += 5 - penalty
    steps += (counts["b"] - 1) * 6
else:
    penalty += 1

# Green Waypoint
if counts["g"] > 0:
    steps += 5 - penalty
    steps += (counts["g"] - 1) * 6
else:
    penalty += 1

    

# Yellow Waypoint
if counts["y"] > 0:
    steps += 5 - penalty
    steps += (counts["y"] - 1) * 6
    penalty = 0
else:
    penalty += 1

# Orange Waypoint
if counts["o"] > 0:
    steps += 5
    steps += (counts["o"] - 1) * 6
else:
    penalty += 1

print("Total steps:", steps)