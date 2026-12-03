
import heapq
from collections import Counter

with open("input.txt", "r") as file:
    text = file.read().split("\n")
    


def most_occuring_ids(text):
    counts = Counter(text)
    return heapq.nsmallest(3, counts,  key=counts.get) # type: ignore

    

result = 1

bottom3 = most_occuring_ids(text)
print(bottom3, "are the least occurring IDs")

for id in bottom3:
    result *= int(id)
    
print("Result :", result)   # 158870400
