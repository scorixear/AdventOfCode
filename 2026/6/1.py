import os, sys
import time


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

    def eccentricity(src, limit):
        dist = {src: 0}
        frontier = [src]
        depth = 0
        while frontier:
            depth += 1
            if depth > limit:
                return float("inf")
            nxt = []
            for u in frontier:
                for v in adj[u]:
                    if v not in dist:
                        dist[v] = depth
                        nxt.append(v)
            if not nxt:
                break
            frontier = nxt
        return depth - 1 if len(dist) == len(adj) else float("inf")

    min_dist, min_node = float("inf"), None
    for node in adj:
        ecc = eccentricity(node, min_dist)
        if ecc < min_dist:
            min_dist, min_node = ecc, node
    print(min_node)


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
