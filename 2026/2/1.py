import os, sys
import time

DIST = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    curr = "r"
    count = 0
    for c in lines[0]:
        if DIST[c] <= DIST[curr]:
            count += 6 - DIST[curr] + DIST[c]
        else:
            count += DIST[c] - DIST[curr]
        curr = c
    print(count)


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
