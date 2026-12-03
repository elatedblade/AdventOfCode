class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            new_node.next = new_node
            self.head = new_node
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head

    def traverse(self):

        if not self.head:
            print("Circular Linked List is empty")
            return
        current = self.head
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.head:
                break


circular_list = CircularLinkedList()
circular_list.append("r")
circular_list.append("o")
circular_list.append("y")
circular_list.append("g")
circular_list.append("b")
circular_list.append("v")


print("Traversing Circular Linked List:")
circular_list.traverse()



with open('input.txt', 'r') as file:
    instructions = file.read()

steps = 0

position = circular_list.head

for instruction in instructions:
    if position.data == instruction:
        steps += 6
        continue
    while position.data != instruction:
        position = position.next
        steps += 1
    

print(f"Total steps taken to match instructions: {steps}")
        