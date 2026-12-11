# MST Blitz Solver

![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hellolucyheart/mst-blitz-solver/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hellolucyheart/mst-blitz-solver/reward.svg)

Exact minimum spanning tree solver in pure Python 3 standard library,
built for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` reads the single graph file in `/input` (`n m`, then `m` lines
of `u v w`, weights up to 2^62 - 1) and writes the exact MST total weight
to the matching file in `/output`, or `-1` when the graph is disconnected.

## How it is fast

- **Parsing dominates**, so the guaranteed plain-decimal input format is
  rewritten as a JSON array text and parsed with the standard library's
  C JSON scanner (`_json`, the scanner `json.loads` uses), with a plain
  `map(int, data.split())` fallback.
- **Kruskal with C-side ordering**: edge indices are sorted with the
  weight list's `__getitem__` as key, so comparisons are plain ints in C
  and no per-edge tuple is built.
- **Union-find** stores the negated component size in the root slot of a
  single list, with path halving inlined in the main loop, and stops as
  soon as `n - 1` edges are taken.

Local check: all 7 public examples pass, including the 17,600-vertex /
50,600-edge practice test (about 55 ms of solver time on the build VM,
Python start excluded), plus 300 randomized small graphs verified
against a naive Prim implementation (loops, repeated edges, zero and
near-2^62 weights, disconnected graphs).

Join make.fun with referral code `68wvraae`: https://make.fun/?ref=68wvraae
