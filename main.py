"""Minimum spanning tree total weight, exact and fast.

Reads the single graph file in /input and writes the answer to the
matching file in /output: the exact total weight of a minimum
spanning tree, or -1 when the graph is not connected.

Method: Kruskal's algorithm.  The whole input is parsed in bulk with
map(int, data.split()), which keeps tokenising and integer conversion
inside C.  Edges are then ordered by sorting their indices with the
weight list's __getitem__ as key, so the sort compares plain integers
and never builds per-edge tuples.  Union-find uses iterative path
halving with union by size, inlined in the scan loop, and the scan
stops as soon as the tree has n - 1 edges.  Weights and the total
stay in Python's exact integers throughout, so totals past 2**63 are
written in full.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums  # the slices hold every value the scan needs
    if len(ws) < n - 1:
        return -1
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
