def check(barcode, template_length):
    instruction = list(barcode[:template_length])

    for i in range(len(barcode)):
        j = i % template_length

        if instruction[j] == "?":
            instruction[j] = barcode[i]

        elif barcode[i] != "?" and instruction[j] != barcode[i]:
            return False

    return True


with open("input.txt", "r") as f:
    data = f.read().replace("\n", "").splitlines()

total_instructions = 0

for barcode in data:
    for template_length in range(1, len(barcode) + 1):
        if check(barcode, template_length):
            break

    total_instructions += template_length

print(total_instructions)