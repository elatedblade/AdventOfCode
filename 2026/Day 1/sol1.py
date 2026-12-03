
import heapq
from collections import Counter

with open("input.txt", "r") as file:
    text = file.read().split("\n")
    


def most_occuring_ids(text):
    counts = Counter(text)
    return heapq.nlargest(3, counts,  key=counts.get) # type: ignore

    

result = 1

top3 = most_occuring_ids(text)
print(top3, "are the most occurring IDs")

for id in top3:
    result *= int(id)
    
print(result)   # 329571312

