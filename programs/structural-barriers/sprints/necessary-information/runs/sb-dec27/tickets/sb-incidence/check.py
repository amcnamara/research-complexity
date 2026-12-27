"""Exact finite tests. Run with python3 -B check.py in this directory."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def union(sets):
    return frozenset().union(*sets)


def trim(labels, n, tau_sq):
    """Round (1-tau) n up and test each deficit without floating point."""
    assert 0 < tau_sq < 1
    t = n - isqrt(int(tau_sq * n**2))
    assert 0 < t <= n and (n - t)**2 <= tau_sq * n**2 < (n - t + 1)**2
    loss = {u: n - len(a) for u, a in labels.items()}
    assert min(loss.values()) >= 0
    assert sum(loss.values()) <= tau_sq * len(labels) * n
    z = {u for u, d in loss.items() if d**2 > tau_sq * n**2}
    assert len(z)**2 <= tau_sq * len(labels)**2
    # Make neighboring rows trim from opposite ends to stress the batch cap.
    out = {u: frozenset(sorted(a, reverse=bool(u % 2))[:t])
           for u, a in labels.items() if u not in z}
    assert all(len(a) == t and a <= labels[u] for u, a in out.items())
    return t, z, out


def tree():
    """Synthetic local projections, with caps on the whole original requests."""
    h, q, threshold, depth = 24, 12, 11, 3
    rows = frozenset(range(h))
    groups = [frozenset(range(i, min(i+6, h))) for i in range(1, h, 6)]
    batches = {frozenset([u]) for u in rows} | {g | {0} for g in groups}
    assert F(3, 4)**depth * h <= threshold < F(3, 4)**(depth-1) * h
    witnesses = set()

    def columns(w):
        if len(w) <= threshold:
            return [w] * q + [frozenset()] * (h - q)

        # One universal column is discarded. The root uses two different
        # pairings of the four groups. Large descendants change the lists.
        if w == rows:
            pairs = [(0, 1), (2, 3), (0, 2), (1, 3)]
            raw = [rows]
            for (a, b), copies in zip(pairs, [6, 6, 5, 5]):
                raw.extend([groups[a] | groups[b]] * copies)
        else:
            a, b = [g for g in groups if g <= w]
            assert a | b == w
            raw = [rows] + [a] * 11 + [b] * 11
        raw.append(frozenset())
        witnesses.add(tuple(raw))
        lists = {u: {i for i, col in enumerate(raw) if u in col} for u in rows}
        assert all(len(union(lists[u] for u in s)) <= q for s in batches)
        m = len(w)
        d, beta = F(q, h), F(m, h)
        f = [F(len(col & w), m) for col in raw]
        deficit = sum(d - F(len(lists[u]), h) for u in w)
        variance = sum((v - d)**2 for v in f)
        budget = deficit + beta**2 * variance / 4
        bad = [i for i, v in enumerate(f) if v > F(3, 4)]
        assert len(bad) == 1 and len(bad) <= 256 * budget / beta**2
        kept = [frozenset() if i in bad else w & col for i, col in enumerate(raw)]
        lost = q*m - sum(map(len, kept))
        assert lost == h * deficit + m * sum(f[i] for i in bad)
        assert 0 <= lost <= h * budget + 256 * m * budget / beta**2
        assert lost <= q * m * 514 * budget / (h * F(threshold, h)**2)
        return kept

    level = {(): rows}
    delta, mass = F(0), [h]
    fragments = set()
    for j in range(1, depth+1):
        nxt = {}
        for prefix, w in level.items():
            kids = columns(w)
            assert len(kids) == h
            assert all(v <= w and len(v) <= max(threshold, F(3, 4)*len(w)) for v in kids)
            for s in batches:
                assert sum(bool(v & s) for v in kids) <= q * bool(w & s)
                if s & w and (s & w) not in batches:
                    fragments.add(s & w)
            delta = max(delta, 1 - F(sum(map(len, kids)), q*len(w)))
            for i, v in enumerate(kids):
                if v:
                    nxt[prefix + (i,)] = v
        level = nxt  # empty nodes have no nonempty children
        mass.append(sum(map(len, level.values())))
        assert mass[-1] >= h * q**j * (1 - delta)**j >= h * q**j * (1 - j*delta)
        assert all(sum(bool(w & s) for w in level.values()) <= q**j for s in batches)

    assert fragments and len(witnesses) > 1 and len(set(level.values())) < len(level)
    assert max(map(len, level.values())) <= threshold
    labels = {u: {p for p, w in level.items() if u in w} for u in rows}
    assert sum(map(len, labels.values())) == mass[-1]
    n = q**depth
    # Small examples use the actual maximum one-step loss in (4).
    t, z, kept = trim(labels, n, depth*delta)
    assert z == {0}
    freq = Counter(p for a in kept.values() for p in a)
    sizes = [len(union(kept[u] for u in s-z)) for s in batches]
    assert min(sizes) == 0 and t < max(sizes) <= n and max(freq.values()) <= threshold
    print(f"Tree mass {mass}, {len(level)} paths over {len(set(level.values()))} live sets,"
          f" {len(fragments)} unlisted fragments, {len(witnesses)} witnesses")
    print(f"Loss {delta}, cap {n}, t {t}, deleted {sorted(z)},"
          f" maximum label frequency {max(freq.values())}, maximum union {max(sizes)}")

    # Equality with the deletion threshold must survive. The next row fails.
    edge = {u: set(range(10 - d)) for u, d in enumerate([2, 3] + [0]*11)}
    t, z, _ = trim(edge, 10, F(1, 25))
    assert t == 8 and z == {1}

def scale():
    """Use a rational upper bound on L in the theorem's full prescription."""
    h = 2**90
    q = h//2
    budget = 2**10
    assert 7 * (1 + 90) <= budget  # ln 2 < 1
    eps = F(1, 2**20)
    assert h * eps**4 == budget
    k = 0
    while F(3, 4)**k > eps:
        k += 1
    tau_sq = k * 514 * F(budget, h) / eps**2
    n = q**k
    t = n - isqrt(int(tau_sq * n**2))
    assert 0 < tau_sq < F(1, 5000)**2
    assert 0 < t <= n and F(n-t, t) < F(1, 4999)
    print(f"Scale h=2^90, depth {k}, deletion fraction below 1/5000,"
          " excess ratio below 1/4999")


def protocol():
    """Finite deterministic code with a separate field for exceptional letters."""
    h, z = 15, 2
    full = (1 << h) - 1
    bits = [1 << i for i in range(h)]
    rows = range(h)
    special = (13, 14)
    groups = [tuple(range(5)), tuple(range(5, 9)), tuple(range(9, 13))]

    def mask(indices):
        return sum(bits[i] for i in set(indices))

    # Each ordinary list omits a triple. Hitting all triples in the
    # first family needs six letters. Hitting all disjoint ones needs five.
    blocks = [range(4), range(4, 8), range(8, 11), range(11, 14)]
    first = [full ^ mask(c) for group in blocks for c in combinations(group, 3)]
    others = [full ^ mask(range(i, i+3)) for i in range(0, h, 3)]
    families = [first, others, others]
    boxes = list(product(*families))
    extra = [mask(c) for c in combinations(rows, z)]
    b = (comb(h, z) - 1).bit_length()
    assert b == 7 and len(extra) == 105 <= 2**b
    assert len(boxes) == 250 <= 2**(h-b)

    # Every word has one of these supports on each group. First-cover
    # selection in the three families gives a single product box.
    checked = 0
    for group, family in zip(groups, families):
        assert all(m.bit_count() == 12 for m in family)
        for d in range(1, len(group)+1):
            for support in combinations(rows, d):
                needed = mask(support)
                assert any(needed & ~m == 0 for m in family)
                checked += 1
    for word in product(rows, repeat=z):
        needed = mask(word)
        e = next(m for m in extra if needed & ~m == 0)
        assert e.bit_count() == z and all(e & bits[i] for i in word)

    requests = [(u,) for u in rows] + [special] + [g + special for g in groups]
    caps = Counter()
    for a, e in enumerate(extra):
        for j, box in enumerate(boxes):
            private = (a << (h-b)) | j
            assert private < 2**h
            named = boxes[private & ((1 << (h-b)) - 1)]
            padded = extra[private >> (h-b)]
            lists = [m for m, g in zip(named, groups) for _ in g] + [padded]*z
            for s in requests:
                needed = 0
                for u in s:
                    needed |= lists[u]
                assert needed != full
                caps[needed.bit_count()] += 1
    assert max(caps) == 14

    # For any missing index, complete a table to even parity by changing
    # only that bit. The public decoder sees just the low fourteen bits.
    for v in range(1 << h):
        for hole in bits:
            completed = v ^ (hole if v.bit_count() % 2 else 0)
            report = completed & ((1 << (h-1))-1)
            decoded = report | ((report.bit_count() % 2) << (h-1))
            assert decoded == completed and ((decoded ^ v) & (full ^ hole)) == 0
    print(f"Protocol {checked} ordinary supports, {h**z} exceptional words,"
          f" {len(extra)*len(boxes)} supplier names, {sum(caps.values())} unions,"
          f" {h*2**h} table completions, {h-1} report bits")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization so assertions are enabled")
    tree()
    scale()
    protocol()
