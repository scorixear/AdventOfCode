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
    for dy in range(x + 1):
        for dx in range(1, len(lines[0]) - x):
            if (
                y + dy < len(lines)
                and x + dx < len(lines[0])
                and lines[y + dy][x + dx] == "#"
            ):
                if y + dx < len(lines) and x - dy >= 0 and lines[y + dx][x - dy] == "#":
                    if (
                        y + dx + dy < len(lines)
                        and x - dy + dx < len(lines[0])
                        and x - dy + dx >= 0
                        and lines[y + dx + dy][x - dy + dx] == "#"
                    ):
                        count += 1
    return count


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
