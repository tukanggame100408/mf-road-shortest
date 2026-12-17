"""Multi-source Dijkstra over a batch of road-network test cases.

Input file (first file found in $MAKEFUN_INPUT_DIR, whitespace-separated ints):
    T
    per case: N M S, then S hub node ids, then M triples "u v w" (directed, weight w)

For each case, every hub starts at distance 0 and shortest paths propagate
outward; we report how many nodes are reachable and the sum of their distances.

Writes one line per case to "<input basename>.out" in $MAKEFUN_OUTPUT_DIR.
"""

import os, sys
from heapq import heappush, heappop

def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outp, exist_ok=True)
    fn = os.listdir(inp)[0]
    nums = list(map(int, open(os.path.join(inp, fn), "rb").read().split()))
    p = 0
    T = nums[p]; p += 1
    res = []
    for _ in range(T):
        N = nums[p]; M = nums[p + 1]; S = nums[p + 2]; p += 3
        hubs = nums[p:p + S]; p += S
        adj = [[] for _ in range(N)]
        for _ in range(M):
            u = nums[p]; v = nums[p + 1]; w = nums[p + 2]; p += 3
            adj[u].append((v, w))
        INF = 1 << 62
        dist = [INF] * N
        h = []
        for hb in hubs:
            dist[hb] = 0
            h.append((0, hb))
        while h:
            d, u = heappop(h)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(h, (nd, v))
        cnt = 0
        tot = 0
        for d in dist:
            if d < INF:
                cnt += 1
                tot += d
        res.append(f"{cnt} {tot}")
    with open(os.path.join(outp, os.path.basename(fn)[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(res) + "\n")

main()
