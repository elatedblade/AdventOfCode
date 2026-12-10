from itertools import chain, product
from collections import deque

def do_button(x, button):
    if button.startswith('[/'):
        by = int(button[len('[/'):-1])
        return x//by
    
    elif button.startswith('[*'):
        by = int(button[len('[*'):-1])
        return x*by
    
    elif len(button)==3:
        by = int(button[1:-1])
        return x*10+by
    
    elif button == '[oct]':
        return int(oct(x)[2:])
    
    elif '->' in button:
        v1,v2 = button[1:-1].split('->')
        return int(str(x).replace(v1,v2))
    
    elif button == '[bksp]':
        return x//10
    
    else:
        assert False


with open("input.txt", "r") as file:
    data = file.read().strip()
    



buttons = data.split()

def solve(buttons, limit=9999):
    seen = {0}
    q = deque([0])
    while q:
        x = q.popleft()
        for button in buttons:
            y = do_button(x, button)
            if y <= limit and y not in seen:  # >4 digits: button does nothing
                seen.add(y)
                q.append(y)
    return sum(seen)


example = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split()
print(f"Example: {solve(example)}")
print(f"Result: {solve(buttons)}")
