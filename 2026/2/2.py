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
ORDER = ["r", "o", "y", "g", "b", "v"]


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    programm = {}
    for c in lines[0]:
        if c in programm:
            programm[c] += 1
        else:
            programm[c] = 1

    curr = "r"
    count = 0
    while len(programm) > 0:
        next_color = curr
        while next_color not in programm:
            next_color = ORDER[(ORDER.index(next_color) - 1) % 6]

        if DIST[next_color] <= DIST[curr]:
            dist = 6 - DIST[curr] + DIST[next_color]
        else:
            dist = DIST[next_color] - DIST[curr]
        count += dist
        programm[next_color] -= 1
        curr = next_color
        if programm[next_color] == 0:
            del programm[next_color]
    print(count)


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
