# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vancyou/MST-Blitz-Solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vancyou/MST-Blitz-Solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver. It reads one graph from
`/input/<id>.in` and writes the MST total, or `-1` when the graph is
not connected, to `/output/<id>.out`.

## Algorithm

Kruskal's algorithm with a path-halving, union-by-size disjoint-set
union, tuned for CPython's C-accelerated primitives:

- **Parsing:** one `bytes.split()` plus a lazy `map(int, ...)` over
  the tokens, consumed as `(u, v, w)` triples by `zip` over the same
  iterator — no intermediate list of all integers.
- **Sorting:** a single C-level `list.sort()` on `(weight, u, v)`
  tuples, so equal weights cost nothing extra.
- **Union-find:** iterative finds with path halving, inlined in the
  main loop (no function-call overhead), union by size, and an early
  exit as soon as `n - 1` tree edges are taken.
- **Exact integers throughout:** weights go up to `2**62 - 1` and the
  answer can pass `2**63`, so no floats anywhere; loops and repeated
  edges are handled (loops are skipped, repeats compete on weight).

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network.

## Local results

All 7 kit public examples pass, including the practice test
(17,600 vertices, 50,600 edges) in 0.147 s wall time including
Python startup (cap 1.5 s). At the hidden limits
(n = 50,000, m = 100,000) the slowest local case ran in 0.316 s
(hidden caps are 1.05–1.28 s per test).

---

<sub>Entered on [make.fun](https://make.fun/?ref=a6m2an3y&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
