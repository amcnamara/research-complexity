"""Joint rooted refinements and clock arithmetic on explicit finite examples."""

from collections import Counter


def add(g, i, j):
    assert i != j
    g[i].add(j)
    g[j].add(i)


def ball(g, x, r):
    points = {x}
    for _ in range(r):
        points |= set().union(*(g[z] for z in points))
    return points


def compress(g, starts, q):
    live = {i for i, ns in enumerate(g) if ns}
    k = len(g).bit_length()
    keep = set()
    for x in starts:
        keep |= ball(g, x, q+1) & live
        # Use the actual ball for this finite check of the spare condition.
        assert len(live) > len(ball(g, x, q-1)) + k + 1
    left = sorted(live - keep)
    assert len(left) >= 5
    h = [ns & keep if i in keep else set() for i, ns in enumerate(g)]
    if len(left) % 2:
        a, b, c = left[-3:]
        add(h, a, b)
        add(h, b, c)
        left = left[:-3]
    for a, b in zip(left[::2], left[1::2], strict=True):
        add(h, a, b)
    assert {i for i, ns in enumerate(h) if ns} == live
    assert max(map(len, h)) <= k
    return h


def equivalent(g, h, root, q):
    # Each response records the available old colors at equality, edge
    # and distinct nonedge. Use a common dictionary across both graphs.
    def refine(graph, colors, codes):
        total = Counter(colors)
        res = []
        for v, ns in enumerate(graph):
            near = Counter(colors[x] for x in ns)
            far = frozenset(c for c in total if total[c] > near[c] + (c == colors[v]))
            key = colors[v], frozenset(near), far
            res.append(codes.setdefault(key, len(codes)))
        return res

    a, b = ([v == root for v in range(len(graph))] for graph in (g, h))
    for _ in range(q):
        common = {}
        a = refine(g, a, common)
        b = refine(h, b, common)
        if a[root] != b[root]:
            return False
    return True


def locality():
    comparisons = 0
    for n in [127, 128, 129, 255, 256, 257]:
        k = n.bit_length()
        live = n-k
        g = [set() for _ in range(n)]
        for v in range(live-1):
            add(g, v, v+1)
            if v % 3 == 1 and v+2 < live:
                add(g, v, v+2)
        # The live starts have overlapping balls. All other selected
        # starts are isolated. The full list realizes both signs for
        # "my singleton has a neighbor".
        starts = list(range(k)) + list(range(live, n))
        for q in (2, 3, 4, 5):
            h = compress(g, starts, q)
            assert g != h
            for v in starts:
                assert equivalent(g, h, v, q)
                comparisons += 1
    # Replacing surplus live vertices by isolates is unsafe even at rank two.
    path = [set() for _ in range(20)]
    for v in range(19):
        add(path, v, v+1)
    wrong = [ns & set(range(8)) if i < 8 else set() for i, ns in enumerate(path)]
    assert not equivalent(path, wrong, 0, 2)
    print(comparisons, "root comparisons, rejected isolation shortcut")


def ceil_root(n, power):
    lo, hi = 0, n
    while hi > lo+1:
        mid = (hi+lo)//2
        if mid**power < n:
            lo = mid
        else:
            hi = mid
    return hi


def timing():
    # Synthetic earliest acceptance times only. No simulation search.
    total = enlarged = earlier = verified = 0
    for a in (1, 2, 3, 5, 8, 17):
        for t in range(1, 2049):
            m = ceil_root(t+1, a)
            deadline = m**a - 1
            assert (m-1)**a - 1 < t <= deadline
            # Below the graph onset the algorithm uses direct finite handling.
            # Check the integer endpoint identity independently of that onset.
            for b in {2, max(2, m-1), m, m+1}:
                for size in [2**(b+2)-1, 2**(b+2), 2**(b+3)-1, 2**(b+3)]:
                    assert (size.bit_length() == b+3) == (2**(b+2) <= size < 2**(b+3))
                    if size.bit_length() == b+3 and size <= 2**(m+2):
                        assert b**a-1 <= deadline
            j = ceil_root(t, a)
            s = j**a
            assert (j-1)**a < t <= s
            for first in (0, t-1, t, t+1, deadline+1, None):
                expect = first is not None and first <= t
                reply = first is not None and first <= deadline
                assert (reply and first <= t) == expect
                enlarged += int(reply and not expect)
                # A successful proof for the larger bound must be sound
                # through the target time. An absent proof proves nothing.
                if first is None or first > s:
                    assert not expect
                    verified += 1
                elif first > t:
                    earlier += 1
                total += 1
    for length in range(35):
        for work in [1, 2, 3, 7, 8, 9, 2**100-1, 2**100, 2**100+1]:
            stage = max(1, length, (work-1).bit_length())
            assert length <= stage and work <= 2**stage <= 2**(length+1)*work
    print(total, "deadlines,", enlarged, "overshoots,", earlier,
          "short no instances before acceptance,", verified, "sound upper certificates")


if __name__ == "__main__":
    locality()
    timing()
