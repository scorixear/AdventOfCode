import os, sys
import time


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    total = 0
    for line in lines:
        total += find_inst(line)
    print(total)


def find_inst(line):
    for p in range(1, len(line) + 1):
        seen = {}
        valid = True
        for i, c in enumerate(line):
            if c == "?":
                continue
            if i % p in seen and seen[i % p] != c:
                valid = False
                break
            if i % p not in seen:
                seen[i % p] = c
        if valid:
            return p
    return len(line)


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
