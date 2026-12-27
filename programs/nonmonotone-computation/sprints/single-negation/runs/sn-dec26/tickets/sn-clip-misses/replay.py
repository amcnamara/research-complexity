"""Small structural fixtures. Run with Python 3.10+ without -O from the repo."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

compiler = Path("programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire")
sys.path.insert(0, str(compiler.resolve()))
from compiler import Positive, supports  # noqa: E402


def bits(x):
    while x:
        e = x & -x
        yield e
        x ^= e


def minimal(table):
    return [x for x in sorted(table)
            if table[x] and all(not table[x ^ e] for e in bits(x))]


def sub(x, y):
    return not x & ~y


def produce(n, words, one, zero):
    """Share all prefix conjunctions. Restrict only after forming minterms."""
    c = Positive(n)
    wire = {0: 1}
    for word in words:
        u = 0
        for e in bits(word):
            v = 1 if e & one else 0 if e & zero else e.bit_length() + 1
            if u | e not in wire:
                wire[u | e] = c.add("&", wire[u], v) if u else v
            u |= e
    lower = c.fold("|", (wire[w] for w in words))
    return c, lower, c.add("&", lower, lower)


def check_budget(c, root, inside, misses, p, stats):
    """Choose a proof of each minimal miss, then recombine their records."""
    records = defaultdict(set)

    def choose(v, s, t):
        if v not in c.gates:
            return
        op, a, b = c.gates[v]
        boundary = s & t
        if op == "|":
            u = a if s in inside[a] else b
            assert s in inside[u]
            records[v].add((boundary, u))
            choose(u, s, t)
        else:
            x, y = min((x, y) for x in inside[a] for y in inside[b] if x | y == s)
            u, w = x & (t | y), y & (t | x)
            records[v].add((boundary, u, w))
            choose(a, x, y | t)
            choose(b, y, x | t)

    for s in misses:
        assert s in inside[root]
        choose(root, s, 0)
    z = sum(map(len, records.values()))
    stats["records"] += z
    # Store all resulting supports and their least achieved budget.
    out = defaultdict(dict)

    def get(v, d):
        if v not in c.gates:
            return {x: (x & ~d).bit_count() for x in inside[v]}
        return out[v, d]

    for v, (op, a, b) in c.gates.items():
        def emit(s, cost):
            assert s in inside[v] and (s & ~d).bit_count() <= cost
            if cost < p:
                out[v, d][s] = min(cost, out[v, d].get(s, p))

        for d, *children in sorted(records[v]):
            if op == "|":
                for x, i in get(children[0], d).items():
                    emit(x, i)
            else:
                u, w = children
                for x, i in get(a, u).items():
                    for y, j in get(b, w).items():
                        emit(x | y, i + j + ((u | w) & ~d).bit_count())
    assert all(get(root, 0)[s] == s.bit_count() for s in misses)
    return get(root, 0)


def run_case(n0, ys, d, a, p, b, stats, one=0, zero=0, extra=0, any_new=False):
    """Old bits, fixed constants, and optionally fresh marker labels."""
    assert all((y & z).bit_count() < d for y, z in combinations(ys, 2))
    assert d <= a < p <= b and not one & zero
    n = n0 + extra
    old = (1 << n0) - 1
    new = ((1 << n) - 1) ^ old
    assert not ((one | zero) & new)
    labels = ((1 << n) - 1) ^ (one | zero)
    split = p - one.bit_count()

    def clear(x):
        return not any(sub(x, y) for y in ys)

    def clip(x, i, j):
        s = (x & old).bit_count()
        return s > j or (s >= i and clear(x & old))

    target, l, u = {}, {}, {}
    for x in range(1 << n):
        e = bool(x & new)
        high = x.bit_count() >= p
        marker = e and (any_new or x.bit_count() >= p - 1)
        target[x] = clip(x, a, b) or marker
        l[x] = clip(x, a, p - 1) or marker
        u[x] = high and (clip(x, p, b) or e)
        assert (l[x], u[x]) == (target[x] or high, target[x] and high)

    words = [x for x in minimal(l) if not (any_new and x & new)]
    c, lower, root = produce(n, words, one, zero)
    doubled = root
    if any_new:
        either = c.fold("|", range(n0 + 2, n + 2))
        root = c.add("|", root, either)
        for e in bits(labels):
            assert any(not target[x | one] and target[x | one | e]
                       for x in range(1 << n) if sub(x, labels))
    ins, outs = supports(c, root)
    assert ins[lower] == {x & labels for x in words if not x & zero}
    assert ins[lower] <= ins[root]
    assert all((s | one).bit_count() >= d for s in ins[lower])
    stats["splits"] += 1
    stats["gates"] += len(c.gates)
    stats["high accepted"] += sum(clear(s | one) and s.bit_count() >= split
                                  for s in ins[root])
    stats["pin changes"] += sum(clear(s) != clear(s | one) for s in ins[root])

    # Factor every support-quotient matrix, including both occurrences of
    # each shared wire. Columns with pins enlarged can have at most one fit.
    rects = 0
    for v in ins:
        if not ins[v] or not outs[v]:
            continue
        stats["nodes"] += 1
        stats["entries"] += len(ins[v]) * len(outs[v])
        if v == doubled or (any_new and (v > doubled or n0 + 2 <= v < n + 2)):
            assert outs[v] == {0}
            if v != doubled and v != root:
                assert all(clear(x | one) for x in ins[v])
            rects += int(any(clear(x | one) for x in ins[v]))
            continue
        used = set()
        for t in outs[v]:
            assert (t | one).bit_count() >= d
            fits = [y for y in ys if sub(t | one, y)]
            assert len(fits) <= 1
            column = labels & ~fits[0] if fits else 1 << n
            for s in ins[v]:
                points = (s | (1 << n)) & column
                assert bool(points) == clear(s | t | one)
                used.update(bits(points))
        rects += len(used)
    stats["rectangles"] += rects
    m = len(c.gates) - 1
    assert rects <= (2 * m + 1) * (labels.bit_count() + 1) + 1
    misses = {x: target[x | one] and x.bit_count() < split
              for x in range(1 << n) if sub(x, labels)}
    via_records = check_budget(c, root, ins, minimal(misses), split, stats)
    for x in misses:
        stats["inputs"] += 1
        high = x.bit_count() >= split
        value = target[x | one]
        upper = u[x | one]
        assert (upper or (not high and l[x | one])) == value
        assert any(sub(s, x) for s in ins[root]) == l[x | one]
        accepted = any(sub(s, x) and clear(s | one) for s in ins[root])
        default = any(sub(s, x) and s.bit_count() < split for s in ins[root])
        budget = any(sub(s, x) for s in via_records)
        assert (upper or accepted) == (upper or default) == (upper or budget) == value

    if any_new:
        stats["fresh OR"] += 1
    elif extra:
        words = [s for s in ins[lower] if sub(s, new) and s.bit_count() == p - 1]
        assert len(words) == comb(extra, p - 1)
        for x, y in product(words, repeat=2):
            assert ((x | y).bit_count() < p) == (x == y)
            assert clear(x | y)
            if x == y:
                assert x.bit_count() + y.bit_count() >= p
        stats["diagonals"] += len(words)
        stats["square"] += len(words)**2

def drop_separation():
    # d=a=2, p=3, b=4. The outside c is a full minimum lower proof
    # via threshold. x is another. r is a minimal non-fitting support.
    y, z, c, x, r = 0b01111, 0b10111, 0b00111, 0b01011, 0b11000
    lower = {s: s.bit_count() >= 3 or
             (s.bit_count() >= 2 and not sub(s, y) and not sub(s, z))
             for s in range(32)}
    assert {c, x, r} <= set(minimal(lower))
    assert sub(c, y & z)
    assert sub(c | x, y) and x & ~z  # one possible fit gives a false positive
    assert not sub(c | r, y) and not sub(c | r, z)
    assert sub(r, y | z)  # no label outside both possible fits


def incidence():
    # Evaluation against t^3 of polynomials of degree at most two.
    # Check marginals as exact integers, including conditioning on a label.
    q = 5
    masks = [sum(1 << t for t in range(q)
                 if (a + b*t + c*t*t - t**3) % q == 0)
             for a, b, c in product(range(q), repeat=3)]
    assert max(map(int.bit_count, masks)) == 3
    assert max((x & y).bit_count() for x, y in combinations(masks, 2)) == 2
    trials = 0
    for core in (0, *(1 << i for i in range(q))):
        live = [x for x in masks if sub(core, x)]
        assert len(live) == q ** (3 - core.bit_count())
        for t in range(1 << q):
            if t & core or (t | core).bit_count() > 3:
                continue
            dist = Counter(x & t for x in live)
            for s in range(1 << q):
                if sub(s, t):
                    trials += 1
                    assert (dist[s] * q**t.bit_count() ==
                            len(live) * (q - 1)**(t ^ s).bit_count())
    print("incidence words, patterns", len(masks), trials)


def replay():
    stats = Counter()
    ys = (0b0001111, 0b0110001, 0b1010010, 0b1100100)
    for a, p, b in product(range(2, 6), repeat=3):
        if a < p <= b:
            run_case(7, ys, 2, a, p, b, stats)
    for i, j in product(range(7), repeat=2):
        if i != j:
            run_case(7, ys, 2, 2, 4, 5, stats, 1 << i, 1 << j)
    for p in (3, 4):
        run_case(5, (0b00111, 0b11100), 2, 2, p, 4, stats, extra=4)
    for p in (3, 4):
        # Bit 2 occurs in both excluded sets. This target ignores it.
        run_case(5, (0b00111, 0b11100), 2, 2, p, 4, stats, zero=4,
                 extra=3, any_new=True)
    assert stats["pin changes"] and stats["diagonals"] and stats["high accepted"]
    print(dict(stats))
    drop_separation()
    incidence()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable assertions")
    replay()
