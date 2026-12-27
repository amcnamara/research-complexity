"""Finite structural checks for fiber.md and queries.md. Standard library only."""
from fractions import Fraction as Rat
from itertools import combinations
from math import prod


def rates(cube, distinct, accept):
    return (Rat(len(distinct & accept), len(distinct)),
            Rat(len(accept - distinct), len(cube - distinct)))


def controls(w):
    m = 1 << w
    Q = m * m
    cube = set(range(Q**m))
    distinct = {x for x in cube if len({x // Q**i % Q for i in range(m)}) == m}
    p = Rat(len(distinct), len(cube))
    assert p == prod(1 - Rat(i, Q) for i in range(m))
    for h in [Rat(0), Rat(1, 2), Rat(1)]:
        a, b = (h * u + (1 - h) * v for u, v in zip(
            rates(cube, distinct, cube), rates(cube, distinct, set())))
        assert a == b == h
    # Mix a one-parity decoder with an always-accept decoder. Neither seed
    # by itself meets both averaged error budgets. Each has exactly one
    # correctly accepted image. Check (1) using exact rational powers.
    half = {x for x in cube if (x ^ (x // Q)) & 1}
    a0, b0 = rates(cube, distinct, half)
    a, b = (a0 + 1) / 2, (b0 + 1) / 2
    u = p * a + (1 - p) * b
    assert a0 < a and b < 1 and a > b and u == Rat(3, 4)
    if w == 1:
        e = m * (1 - p) * (a - b) / u
        assert (p * a)**e.denominator * Rat(4, 3)**e.numerator <= 1
    for t in range(1, 2 * w + 1):
        # Guard on the t low bits of the first two words (reverse bit order).
        def report(x):
            g = ((x ^ (x // Q)) % 2**t == 0)
            return g, x if g else 0

        accept = {x for x in cube if not report(x)[0]}
        a, b = rates(cube, distinct, accept)
        assert p * a + (1 - p) * b == 1 - Rat(1, 2**t)
        assert a - b == a / (Q * (1 - p)) > 0
        assert len({report(x) for x in accept & distinct}) == 1
        assert len({report(x) for x in cube - accept}) == len(cube - accept)
        if t < 2 * w:
            assert distinct - accept
    for x in cube:
        words = [x // Q**i % Q for i in range(m)]
        assert (x in distinct) == all(u ^ v for u, v in combinations(words, 2))
    print(f"w={w}: {len(distinct)}/{len(cube)} distinct, {2*w} guards")


def flats():
    """All affine cells in dimension four, including points and the whole cube."""
    cube = frozenset(range(16))
    seen, todo = {cube}, [cube]
    while todo:
        cell = todo.pop()
        for mask in range(1, 16):
            half = frozenset(x for x in cell if (mask & x).bit_count() % 2)
            for child in (half, cell - half):
                if child and child not in seen:
                    seen.add(child)
                    todo.append(child)
    return seen


def probe(x, mask):
    return (x & mask).bit_count() % 2


# Each triple is a root and two child parity masks. Includes redundant tests.
trees = ((3, 7, 3), (6, 9, 10), (12, 3, 15))


def report(x):
    return tuple(probe(x, tree[1 + probe(x, tree[0])]) for tree in trees)


def split(cell, bit, x):
    """Follow one adaptive path, skipping equations implied on the current cell."""
    root, left, right = trees[bit]
    first = []
    for mask in [root, right if probe(x, root) else left]:
        keep = frozenset(u for u in cell if probe(u, mask) == probe(x, mask))
        if keep != cell:
            assert len(keep) * 2 == len(cell)
            first.append(cell - keep)
            cell = keep
    assert all(report(u)[bit] == report(x)[bit] for u in cell)
    return first, cell


def partition(cell, targets, *, single):
    """For a prescribed output retain only its fiber. Otherwise decide both sides."""
    reached = {report(x) for x in cell}
    live = reached & targets
    if reached <= targets:
        return [cell]
    if not live:
        return [] if single else [cell]
    bit = next(i for i in range(3) if len({y[i] for y in reached}) > 1)
    majority = 2 * sum(y[bit] for y in live) >= len(live)
    x = min(u for u in cell if report(u)[bit] != majority)
    first, match = split(cell, bit, x)
    assert 1 <= len(first) <= 2
    assert all(len(c) * 2**i == len(cell) for i, c in enumerate(first, 1))
    assert len(match) * 2**len(first) == len(cell)
    assert 2 * len({report(u) for u in match} & live) <= len(live)
    if single:
        assert len(targets) == 1 and not any(report(u) in live for u in match)
    children = first if single else first + [match]
    return [leaf for c in children for leaf in partition(c, targets, single=single)]


def exhaustive():
    cells = flats()
    assert len(cells) == 307
    cube = frozenset(range(16))
    distinct = frozenset(x for x in cube if x % 4 != x // 4)
    outputs = sorted({report(x) for x in cube})
    assert len(outputs) >= 4
    checks = 0
    for cell in cells:
        codim = 4 - (len(cell).bit_length() - 1)
        assert Rat(len(cell & distinct), len(cell)) <= Rat(3, 4) * (1 + Rat(codim, 2))
        for y in outputs:
            parts = partition(cell, {y}, single=True)
            fiber = {x for x in cell if report(x) == y}
            assert set().union(*parts) == fiber
            assert sum(map(len, parts)) == len(fiber)
            # For r=2, (z/2) = 4/7.
            assert sum(Rat(4, 7)**(len(cell).bit_length() - len(c).bit_length())
                       for c in parts) <= 1
        for k in range(len(outputs) + 1):
            for targets in combinations(outputs, k):
                target = set(targets)
                parts = partition(cell, target, single=False)
                assert sum(map(len, parts)) == len(cell) and set().union(*parts) == cell
                assert all(c in cells and len({report(x) in target for x in c}) == 1
                           for c in parts)
                depth = sum(len(c) * (len(cell).bit_length() - len(c).bit_length())
                            for c in parts)
                live = len({report(x) for x in cell} & target)
                # Compare integers after exponentiating E[J] <= 6 log2(max(1,2c)).
                assert 2**depth <= max(1, 2 * live)**(6 * len(cell))
                checks += 1
    print(f"{len(cells)} cells, {len(outputs)} outputs, {checks} sparse partitions")


def adaptive():
    # Decide a second sparse query only after rejection of the first.
    # The final answer for transcript (0,1) is zero.
    cube = frozenset(range(16))
    distinct = frozenset(x for x in cube if x % 4 != x // 4)
    target0, target1 = {(0, 0, 0)}, {(0, 1, 1), (1, 0, 0)}
    first = partition(cube, target0, single=False)
    leaves = []
    for c in first:
        if report(min(c)) in target0:
            leaves.append((c, (1,)))
        else:
            leaves.extend((b, (0, int(report(min(b)) in target1)))
                          for b in partition(c, target1, single=False))
    def transcript(x):
        return (1,) if report(x) in target0 else (0, int(report(x) in target1))
    assert all(all(transcript(x) == key for x in c) for c, key in leaves)
    assert set().union(*(c for c, key in leaves)) == cube
    assert sum(len(c) for c, key in leaves) == len(cube)
    depth = sum(len(c) * (5 - len(c).bit_length()) for c, key in leaves)
    charge = sum(6 if len(transcript(x)) == 1 else 18 for x in cube)
    assert depth <= charge
    events = sorted(set(map(transcript, cube)))
    assert len(events) == 3
    for k in range(len(events) + 1):
        for event in combinations(events, k):
            a, b = rates(cube, distinct, {x for x in cube if transcript(x) in event})
            assert 2 * Rat(1, 4) * abs(a - b) <= Rat(depth, len(cube))
    print(f"adaptive: {len(leaves)} leaves, {2**len(events)} transcript events")


def arithmetic():
    for w in range(1, 11):
        m = 1 << w
        p = [Rat(1)]
        for i in range(m):
            p.append(p[-1] * (1 - Rat(i, m*m)))
        assert all(p[m-j] <= p[m] * (1 + Rat(j, m)) for j in range(m+1))
    for r in range(1, 121):
        v = Rat(2**r, 2**(r+1)-1)
        # (2): the largest branch sum is attained at d=r.
        assert 2 * v - 1 <= v**(r+1)
        for d in range(1, r+1):
            assert 2 * (2**d - 1) <= 2**(r+1) - 2
    print("slopes through w=10, branch inequalities through r=120")


if __name__ == "__main__":
    controls(1)
    controls(2)
    exhaustive()
    adaptive()
    arithmetic()
