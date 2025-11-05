from pathlib import Path
import math
import sys

file_name = "q2_1.in"
mode = None
if len(sys.argv) > 1:
    mode = sys.argv[1]

if mode and mode == "r":
    file_name = "q2_1.real"


def main():
    in_file = Path(file_name).read_text().strip()
    CYCLES = 3
    text = in_file.split(",")
    A1, A2 = int(text[0][3:]), int(text[1].strip("]"))
    x, y = 0, 0
    for _ in range(CYCLES):
        # step1 - multipy by thyself
        x, y = x * x - y * y, 2 * (x * y)
        # step2 - diide by 10, 10
        x = math.floor(x / 10)
        y = math.floor(y / 10)
        # step3 - add A
        x += A1
        y += A2

    print(f"[{x},{y}]")


if __name__ == "__main__":
    main()
