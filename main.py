"""Multi-source Dijkstra over a batch of road-network test cases.

Input file (first file found in $MAKEFUN_INPUT_DIR, whitespace-separated ints):
    T
    per case: N M S, then S hub node ids, then M triples "u v w" (directed, weight w)

For each case every hub starts at distance 0 and shortest paths propagate
outward; we report how many nodes are reachable and the sum of their distances.

Writes one line per case to "<input basename>.out" in $MAKEFUN_OUTPUT_DIR.
"""

import os
import sys
from heapq import heapify, heappop, heappush

INF = 1 << 62


def solve_case(N, M, S, nums, p):
    """Run multi-source Dijkstra on one case; return (count, total, new_p)."""
    hubs = nums[p:p + S]
    p += S

    adj = [[] for _ in range(N)]
    for _ in range(M):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))

    dist = [INF] * N
    heap = []
    for hub in hubs:
        dist[hub] = 0
        heap.append((0, hub))
    heapify(heap)

    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))

    count = 0
    total = 0
    for d in dist:
        if d < INF:
            count += 1
            total += d
    return count, total, p


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outp, exist_ok=True)

    files = sorted(os.listdir(inp))
    if not files:
        sys.stderr.write("main.py: no input file in %s\n" % inp)
        return
    fn = files[0]
    with open(os.path.join(inp, fn), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    p = 0
    T = nums[p]
    p += 1
    res = []
    for _ in range(T):
        N = nums[p]
        M = nums[p + 1]
        S = nums[p + 2]
        p += 3
        count, total, p = solve_case(N, M, S, nums, p)
        res.append(f"{count} {total}")

    stem = os.path.splitext(os.path.basename(fn))[0]
    with open(os.path.join(outp, stem + ".out"), "w") as fh:
        fh.write("\n".join(res) + "\n")


main()
