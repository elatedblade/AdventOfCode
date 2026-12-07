from itertools import chain, product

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
    

# data = '[*9] [bksp] [1->9] [9] [0->6] [*8] [2] [/3] [oct]'

buttons = data.split()

combos = list(chain.from_iterable(product(buttons, repeat=r) for r in range(1, len(buttons)+1)))

print(f"Total combinations: {len(combos)}")

result_list = []
for combo in combos:
    display = 0
    for button in combo:
        update = do_button(display, button)
        display = update if update <= 9999 else display 
        
    result_list.append(display)

result = sum(set(result_list))
print(f"Result: {result}")