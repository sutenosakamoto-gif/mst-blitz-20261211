# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sutenosakamoto-gif/mst-blitz-20261211/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sutenosakamoto-gif/mst-blitz-20261211/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the graph file in
`/input` and writes the exact total weight of a minimum spanning tree
to the matching file in `/output`, or `-1` when the graph is not
connected.

## Method

Kruskal's algorithm, tuned for constant factors:

- The whole input is parsed in bulk with `map(int, data.split())`, so
  tokenising and integer conversion stay inside C.
- Edges are ordered by sorting their indices with the weight list's
  `__getitem__` as the key: the sort compares plain integers and no
  per-edge tuples are built.  In local benchmarks this beat tuple
  sorting, packed-integer keys, byte-string weight keys and a
  heap-based Prim on every graph shape tried (dense, chain, star,
  many repeated weights, disconnected, zero/giant weights).
- Union-find uses iterative path halving with union by size, inlined
  in the scan loop, and the scan stops as soon as the tree has
  `n - 1` edges.
- Weights and the total stay in exact Python integers throughout, so
  totals past 2^63 are written in full.

## Verification

- All 7 public examples from the kit reproduce their reference
  answers, including the practice test (17,600 vertices, 50,600
  edges).
- 300 random small graphs (loops, repeated edges, zero weights,
  weights up to 2^62, disconnected cases) match an independent
  Prim implementation.
- A limit-shaped graph (50,000 vertices, 100,000 edges) also matches
  Prim and solves in about 0.18 s locally under Python 3.12.
- Two runs write byte-identical output.
