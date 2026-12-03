# Opening input file
input_file = open("2023/DAY 1/input.txt")
lst = input_file.readlines()
# Closing input file
input_file.close()


digits = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}

# replace spelled numbers with integers

def replace(string):
    