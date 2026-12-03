# Opening input file
input_file = open("2023/DAY 1/input.txt")
lst = input_file.readlines()
# Closing input file
input_file.close()

result = 0

for testcase in lst:
    for start in range(len(testcase)):
        if testcase[start].isdigit():
            first = testcase[start]
            break

    for end in range(len(testcase) - 1, -1, -1):
        if testcase[end].isdigit():
            last = testcase[end]
            break

    concat = first + last
    # typecasting
    result += int(concat)

print(result)
