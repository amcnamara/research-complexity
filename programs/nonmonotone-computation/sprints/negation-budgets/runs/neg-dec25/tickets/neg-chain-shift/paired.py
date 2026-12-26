"""Replay the positive domain circuit on the paired experiment from shift.md."""

import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "neg-chain-bottom"))
from controls import Packed, close  # noqa: E402


def pair(a, b, left):
    return (a, b) if left else (b, a)


def mirror(edge):
    return edge[::-1]


def vertex(i, j, length):
    return 0 if j in (0, length) else i * (length-1) + j


def rim(i, j, length):
    """j starts at 0. Internal positions are 1 through length-2."""
    return pair(vertex(i, j, length), vertex(i, j+1, length), j % 2 == 0)


def labels(n, edges):
    comp = list(range(2*n))
    for row, col in edges:
        a, b = comp[row], comp[n+col]
        comp = [a if v == b else v for v in comp]
    groups = set(comp)
    return len(edges) - 2*n + len(groups), all(comp.count(g) % 2 == 0 for g in groups)


def padding(size, r, d):
    if not r:
        assert d == 0
        return set()
    assert 0 <= d <= (r-1)**2
    a = range(size, size+r)
    edges = {(i+r, i) for i in a} | {(i, i+r) for i in a}
    edges.update((i, size) for i in a)
    edges.update((size, i) for i in a)
    edges.update(list(product(a[1:], repeat=2))[:d])
    return edges


def trials(m, length, w, r=0, d=0):
    core = {rim(i, j, length) for i in range(m) for j in range(length)}
    size = 1 + 2*m*(length-1) - 2*w
    for indices in combinations(range(m), w):
        for sites in product(range(1, length-1), repeat=w):
            opened = list(zip(indices, sites))
            bare = {vertex(i, j+t, length) for i, j in opened for t in (0, 1)}
            t = set(core)
            next_leaf = 1 + m*(length-1)
            for i in range(m):
                for j in range(1, length):
                    v = vertex(i, j, length)
                    if v not in bare:
                        t.add(pair(v, next_leaf, j % 2 == 0))
                        next_leaf += 1
            assert next_leaf == size
            h = t - {rim(i, j, length) for i, j in opened}
            h = h | set(map(mirror, h)) | {(0, 0)}
            t = t | set(map(mirror, t))
            h.update(padding(size, r, d))
            t.update(padding(size, r, d))
            assert labels(size + 2*r, h) == (2*m-2*w+d, True)
            assert labels(size + 2*r, t) == (2*m+d, False)
            yield h, t, opened


def probability(m, alphabet, w, k):
    return Fraction(sum(comb(k, h) * comb(m-k, w-h) * alphabet**h
                        for h in range(w+1)), comb(m, w) * alphabet**w)


def fold(op, identity, wires):
    for x in wires:
        identity = op(identity, x)
    return identity


def prefix(c, wires, w):
    rows = [[c.one] + [c.zero]*w]
    for bit in wires:
        old = rows[-1]
        rows.append([c.one] + [c.either(old[j], c.both(bit, old[j-1]))
                               for j in range(1, w+1)])
    return rows


def communicate(c, marks, w):
    """Transmit two signs of each digit of each of the w sorted addresses."""
    left, right = prefix(c, marks, w), prefix(c, marks[::-1], w)[::-1]
    size = len(marks)
    bits = (size-1).bit_length()
    msg = []
    for j in range(w):
        onehot = [c.both(bit, c.both(left[i][j], right[i+1][w-1-j]))
                  for i, bit in enumerate(marks)]
        msg.append([[fold(c.either, c.zero, (x for i, x in enumerate(onehot) if i >> b & 1 == v))
                     for v in (0, 1)] for b in range(bits)])
    yes, no = [], []
    for i in range(size):
        yes.append(fold(c.either, c.zero, (fold(c.both, c.one, (rails[i >> b & 1]
                    for b, rails in enumerate(word))) for word in msg)))
        no.append(fold(c.both, c.one, (fold(c.either, c.zero, (rails[1-(i >> b & 1)]
                   for b, rails in enumerate(word))) for word in msg)))
    # Sanity checks on the promises of the experiment, outside the circuit.
    assert yes == marks and no == [c.one ^ x for x in marks]
    return yes, no


def check(m, length, w, r=0, d=0):
    instances = list(trials(m, length, w, r, d))
    n = 1 + 2*m*(length-1) - 2*w + 2*r
    graphs = [g for h, t, _ in instances for g in (h, t)]
    positions = sorted(set.union(*graphs))
    idx = {e: j for j, e in enumerate(positions)}
    # One bit lane per H and per T. Wires below this line are positive.
    c = Packed(1)
    c.one = (1 << len(graphs))-1
    x = [sum((e in g) << j for j, g in enumerate(graphs)) for e in positions]
    stars = [([j for j, e in enumerate(positions) if e[side] == i], True, 1)
             for side in range(2) for i in range(n)]
    lower = c.one // 3
    upper = lower << 1

    def site(mask, schedule=()):
        dom = [(c.one, c.both(v, mask.get(e, c.one))) for e, v in zip(positions, x)]
        base, passes = close(c, dom, stars)
        if not schedule:
            return passes
        any_branch = c.zero
        for word in product((0, 1), repeat=len(schedule)):
            checks = stars + [(s, True, b) for s, b in zip(schedule, word)]
            _, branch = close(c, base, checks)
            any_branch = c.either(any_branch, branch)
        return c.both(passes, any_branch)

    assert site({}) == c.one
    # Fixed filters attain the exact count, including overlap across trials.
    counts = []
    for k in range(min(m, 2)+1):
        mask = {}
        for i in range(k, m):
            e = rim(i, 1, length)
            mask[e] = mask[mirror(e)] = c.zero
        schedule = [[idx[rim(i, 0, length)]] for i in range(k)]
        result = site(mask, schedule)
        assert not result & upper
        count = result.bit_count()
        counts.append(count)
        assert Fraction(count, len(instances)) == probability(m, length-2, w, k)

    # Adaptive schedule, depth two. Union of passing branches must preserve
    # both values on every full core edge of the upper input.
    if m > 2:
        dom, _ = close(c, [(c.one, v) for v in x], stars)
        union = [[c.zero, c.zero] for _ in positions]
        first = [idx[rim(0, 0, length)]]
        for b, a in product((0, 1), repeat=2):
            second = [idx[rim(0, 1, length)], idx[rim(1+b, 0, length)]]
            result, ok = close(c, dom, stars + [(first, True, b), (second, True, a)])
            for j, rails in enumerate(result):
                for val in range(2):
                    union[j][val] = c.either(union[j][val], c.both(ok, rails[val]))
        for i in range(m):
            for j in range(length):
                e = rim(i, j, length)
                for edge in (e, mirror(e)):
                    assert all(rail & upper == upper for rail in union[idx[edge]])

    # Earlier k=0 tests reveal missing leaves. Only the encoded message
    # below is needed to construct the final filter.
    start = c.gates
    boundary = 1 + m*(length-1)
    bare = {}
    for i in range(m):
        for j in range(1, length):
            v = vertex(i, j, length)
            mask = {pair(v, leaf, j % 2 == 0): c.zero for leaf in range(boundary, n-2*r)}
            bare[v] = site(mask)
    internal = list(product(range(m), range(1, length-1)))
    marks = [c.both(bare[vertex(i, j, length)], bare[vertex(i, j+1, length)])
             for i, j in internal]
    for lane, (_, _, opened) in enumerate(instances):
        for pos, bit in zip(internal, marks):
            assert (bit >> (2*lane)) & 3 == 3 * (pos in opened)
    hit, miss = communicate(c, marks, w)
    mask = {}
    for l, (i, j) in enumerate(internal):
        e = rim(i, j, length)
        keep = (fold(c.either, c.zero, hit[l+1:l+length-2]) if j == 1 else miss[l])
        mask[e] = mask[mirror(e)] = keep
    assert site(mask) == lower
    print(f"m,L,w={(m,length,w)}, side {n}, trials {len(instances)}, "
          f"fixed counts {counts}, feedback {c.gates-start} binary gates")


if __name__ == "__main__":
    cases = 0
    for m in range(1, 21):
        for w in range(1, m+1):
            for k in range(m+1):
                for alphabet in (2, 4, 6, 14):
                    assert probability(m, alphabet, w, k) <= (
                        Fraction(k, m) + Fraction(1, alphabet))**w
                    cases += 1
    print(cases, "exact probability bounds")
    # Side 47 at rank 288, before one additional isolated pair to reach side 48.
    for h, t, _ in trials(2, 4, 1, 18, 286):
        assert labels(48, h | {(47, 47)}) == (288, True)
        assert labels(48, t | {(47, 47)}) == (290, False)
    for case in [(2, 4, 1), (2, 4, 1, 4, 5), (2, 6, 2), (3, 4, 2), (3, 6, 1)]:
        check(*case)
