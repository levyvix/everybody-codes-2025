from pathlib import Path
import math
import sys

file_name = "q2_2.in"
mode = None
if len(sys.argv) > 1:
    mode = sys.argv[1]

if mode and mode == "r":
    file_name = "q2_2.real"


def main():
    in_file = Path(file_name).read_text().strip()
    text = in_file.split(",")
    A1, A2 = int(text[0][3:]), int(text[1].strip("]"))
    x, y = 0, 0
    for _ in range(100):
        # step1 - multipy by thyself
        # TODO: continue
        x, y = x * x - y * y, 2 * (x * y)
        # step2 - divide by 100k, 100k
        x = math.floor(x / 100000)
        y = math.floor(y / 100000)
        # step3 - add A
        x += A1
        y += A2

    print(f"[{x},{y}]")


if __name__ == "__main__":
    main()
