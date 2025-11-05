from pathlib import Path
import sys

file_name = "q1.in"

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


def swap_places(lst, origin, target):
    lst[origin], lst[target] = lst[target], lst[origin]
    return lst


for inst in instr:
    print(inst)
    direction, times = inst[0], inst[1:]
    if direction == "R":
        new_index = (int(times)) % len(names)
        names = swap_places(names, 0, new_index)
    elif direction == "L":
        new_index = (-int(times)) % len(names)
        names = swap_places(names, 0, new_index)

    print(names[0])
