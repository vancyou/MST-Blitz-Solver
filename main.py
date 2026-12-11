"""Fast exact MST solver (Kruskal) for the make.fun MST Blitz bounty.

Reads one graph from /input/<id>.in (the only file in /input) and
writes the MST total, or -1 when disconnected, to /output/<id>.out.

Python 3.13, standard library only. Exact integers throughout: weights
go up to 2**62 - 1 and the answer can pass 2**63, so no floats anywhere.
"""
import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n <= 1:
        return 0
    if m == 0 or m < n - 1:
        return -1
    # Triples come in u, v, w order; store as (w, u, v) so the sort is
    # by weight. zip() over the same iterator pulls each triple in order.
    # Self-loops can never join the tree, so drop them here: fewer tuples
    # to sort and one less branch in the union-find loop below.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    try:
        names = sorted(os.listdir(INPUT_DIR))
    except OSError:
        names = []
    in_name = next((x for x in names if x.endswith(".in")), None)
    if in_name is None:
        # Local fallback only: grading always supplies /input/<id>.in.
        import sys
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")
        return
    case_id = in_name[:-3]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
