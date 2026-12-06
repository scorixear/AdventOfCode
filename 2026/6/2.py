import os, sys
import time

TARGETS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
QUERY = 2026
# Example: TARGETS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}, QUERY = 7 -> 12,22


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    adj = {}
    for line in lines:
        idx, neighbours = line.split("-")
        idx = int(idx)
        adj.setdefault(idx, [])
        for nb in map(int, neighbours.split(",")):
            adj[idx].append(nb)
            adj.setdefault(nb, []).append(idx)

    def bfs(src):
        dist = {src: 0}
        frontier = [src]
        while frontier:
            nxt = []
            for u in frontier:
                for v in adj[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        nxt.append(v)
            frontier = nxt
        return dist

    # The graph is a full square grid: corners are the only nodes with 2 neighbours.
    corners = [v for v in adj if len(adj[v]) == 2]
    assert len(corners) == 4, "expected a full square grid"
    a = corners[0]
    dist_a = bfs(a)
    side = min(dist_a[c] for c in corners[1:])  # distance to a neighbouring corner
    b = next(c for c in corners if dist_a[c] == side)
    dist_b = bfs(b)

    # Put A at (0,0) and B at (side,0). Then dist_a = x + y and dist_b = (side - x) + y.
    pos = {}
    for v in adj:
        x2 = dist_a[v] - dist_b[v] + side
        y2 = dist_a[v] + dist_b[v] - side
        pos[v] = (x2 // 2, y2 // 2)

    # The 8 rotations/flips of a square grid, as functions of (x, y).
    symmetries = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-x, y),
        lambda x, y: (y, x),
        lambda x, y: (x, -y),
        lambda x, y: (-y, -x),
    ]
    for f in symmetries:
        # Translate so light 1 lands on its target, then check the others.
        fx, fy = f(*pos[1])
        dx, dy = TARGETS[1][0] - fx, TARGETS[1][1] - fy

        def place(v):
            px, py = f(*pos[v])
            return px + dx, py + dy

        if all(place(v) == t for v, t in TARGETS.items()):
            x, y = place(QUERY)
            print(f"{x},{y}")
            return
    print("no orientation fits")


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
