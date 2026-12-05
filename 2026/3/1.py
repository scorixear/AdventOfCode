import os, sys
import time


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    count = 0
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == "#":
                count += count_trees(x, y, lines)
    print(count)


def count_trees(x, y, lines):
    count = 0
    for rx in range(x + 1, len(lines[0])):
        if lines[y][rx] == "#":
            dx = rx - x
            if (
                y + dx < len(lines)
                and lines[y + dx][rx] == "#"
                and lines[y + dx][x] == "#"
            ):
                count += 1
    return count


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
