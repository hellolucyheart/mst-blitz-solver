"""Fastest exact MST solver (Kruskal) for the make.fun MST Blitz bounty.

Reads the single graph file in /input, writes the MST total weight
(or -1 when disconnected) to the matching file in /output.

Speed notes, from local benchmarks on the practice test:
- Parsing dominates, so the guaranteed plain-decimal format
  (digits separated by one space / LF) is turned into a JSON array
  text and parsed with the standard library's C JSON scanner
  (_json, the same scanner json.loads uses) instead of splitting
  and converting every token in Python.  A plain map(int, split())
  fallback covers any scanner surprise.
- Edges are ordered by sorting indices with the weight list's
  __getitem__ as key, so the sort compares plain ints in C and no
  per-edge tuple/packed object is built.
- Union-find stores the negated component size in the root slot of
  one list, with path halving inlined in the Kruskal loop.
"""

import os

try:
    import _json

    class _ScannerContext:
        object_hook = None
        object_pairs_hook = None
        parse_float = float
        parse_int = int
        parse_constant = None
        memo = {}
        strict = True

    _scan = _json.make_scanner(_ScannerContext())
except Exception:  # pragma: no cover - _json ships with CPython
    _scan = None


def parse_numbers(data):
    if _scan is not None:
        try:
            text = data.decode()
            if text.endswith("\n"):
                text = text[:-1]
            array_text = "[" + text.replace(" ", ",").replace("\n", ",") + "]"
            return _scan(array_text, 0)[0]
        except Exception:
            pass
    return list(map(int, data.split()))


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        nums = parse_numbers(handle.read())

    n = nums[0]
    need = n - 1
    if need == 0:
        answer = 0
    else:
        starts = nums[2::3]
        ends = nums[3::3]
        weights = nums[4::3]
        order = sorted(range(len(weights)), key=weights.__getitem__)

        parent = [-1] * n  # root slot holds -size, others hold parent index
        total = 0
        taken = 0
        for i in order:
            u = starts[i]
            v = ends[i]
            root_u = parent[u]
            if root_u < 0:
                root_u = u
            elif parent[root_u] >= 0:
                while parent[root_u] >= 0:
                    if parent[parent[root_u]] >= 0:
                        parent[root_u] = parent[parent[root_u]]
                    root_u = parent[root_u]
                parent[u] = root_u
            root_v = parent[v]
            if root_v < 0:
                root_v = v
            elif parent[root_v] >= 0:
                while parent[root_v] >= 0:
                    if parent[parent[root_v]] >= 0:
                        parent[root_v] = parent[parent[root_v]]
                    root_v = parent[root_v]
                parent[v] = root_v
            if root_u != root_v:
                if parent[root_u] > parent[root_v]:
                    root_u, root_v = root_v, root_u
                parent[root_u] += parent[root_v]
                parent[root_v] = root_u
                total += weights[i]
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as handle:
        handle.write(str(answer) + "\n")


solve()
