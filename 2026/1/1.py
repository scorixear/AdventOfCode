import os, sys
import time


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    counter = {}
    for line in lines:
        if line in counter:
            counter[line] += 1
        else:
            counter[line] = 1
    elems = sorted(list(counter.items()), key=lambda x: x[1], reverse=True)
    print(int(elems[0][0]) * int(elems[1][0]) * int(elems[2][0]))


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
