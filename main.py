#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Reads the single case file in /input/<id>.in and writes one answer per
query to /output/<id>.out.  Standard input/output are not used.

Method: Dijkstra with a binary heap (heapq), run once per distinct query
source, stopping as soon as every target of that source is settled.
Exact Python integers throughout (path totals can exceed 2**53), so no
floats are used anywhere.  Zero-weight edges, self-loops and parallel
edges are all handled; an unreachable target answers -1 and s == t
answers 0.

Only the Python 3.13 standard library is used; no network, no clock,
no randomness.
"""

import os
import sys
from heapq import heappop, heappush


def solve() -> None:
    in_dir = "/input"
    out_dir = "/output"

    names = os.listdir(in_dir)
    if not names:
        return
    in_name = names[0]
    in_path = os.path.join(in_dir, in_name)
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(in_path, "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Adjacency list: adj[u] is a list of (v, w) pairs.
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: src -> {target: [query indices]}.
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        targets = by_src.get(s)
        if targets is None:
            by_src[s] = {t: [qi]}
        else:
            qis = targets.get(t)
            if qis is None:
                targets[t] = [qi]
            else:
                qis.append(qi)

    ans = [-1] * q

    # Reused distance / visited-marker arrays: one allocation, a fresh
    # stamp per source, so no O(N) list is built per source.
    dist = [0] * n
    seen = [0] * n
    mark = 0

    for src, targets in by_src.items():
        mark += 1
        remaining = len(targets)
        dist[src] = 0
        seen[src] = mark
        heap = [(0, src)]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            # Early stop: once every distinct target of this source is
            # settled, its distance is final (heap pops in order), so
            # the search ends here instead of exploring the whole reach.
            qis = targets.get(u)
            if qis is not None:
                for qi in qis:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write("\n".join(str(a) for a in ans))
        fh.write("\n")


if __name__ == "__main__":
    solve()
