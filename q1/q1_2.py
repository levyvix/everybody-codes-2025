from pathlib import Path
import sys

file_name = "q1.in"

# python script.py -> "test" mode
# python script.py r -> "real" mode
mode = None
if len(sys.argv) > 1:
    mode = sys.argv[1]

if mode and mode == "r":
    file_name = "q1.real"

in_file = Path(file_name).read_text().strip()

lines = in_file.splitlines()
names, _, instr = lines
names = names.split(",")
instr = instr.split(",")

curr_name = names[0]
for inst in instr:
    direction, times = inst[0], inst[1:]  # numbers can be bigger than single digit
    curr_index = names.index(curr_name)
    if direction == "R":
        new_index = (curr_index + int(times)) % len(names)
        curr_name = names[new_index]
    elif direction == "L":
        new_index = (curr_index - int(times)) % len(names)
        curr_name = names[new_index]

print(curr_name)
