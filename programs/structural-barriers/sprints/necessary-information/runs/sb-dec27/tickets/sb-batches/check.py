"""Finite checks of the batch argument. Run python3 -B check.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod


def subsets(n, k):
    return tuple(sum(1 << j for j in s) for s in combinations(range(n), k))


# Six rows are pairs on four points. Four large batches are triangles.
PAIRS = subsets(4, 2)
TRIPLES = subsets(4, 3)
H = len(PAIRS)
BATCHES = [tuple(i for i, row in enumerate(PAIRS) if row & y == row) for y in TRIPLES]
REQUESTS = BATCHES + [(i,) for i in range(H)]
WORDS = tuple(product(range(H), repeat=H))
A = F(1, 3)
P = 1 - (1 - A) ** 2


def law(required):
    """Both the original and modified single-column distributions."""
    base = {s: A ** s.bit_count() * (1 - A) ** (4 - s.bit_count()) for s in range(16)}
    forced = base
    for row in required:
        out = Counter()
        for s, w in forced.items():
            if s & row:
                out[s] += w
            else:
                for fresh in range(1, 16):
                    if fresh & row == fresh:
                        q = A ** fresh.bit_count() * (1 - A) ** (2 - fresh.bit_count())
                        out[s | fresh] += w * q / P
        forced = out
    assert sum(forced.values()) == 1
    assert all(all(s & row for row in required) for s in forced)
    raw = {s: w for s, w in base.items() if all(s & row for row in required)}
    assert raw.keys() == forced.keys()
    assert all(P ** len(required) * forced[s] <= raw[s] for s in forced)
    for y in TRIPLES:
        hit = sum(w for s, w in forced.items() if s & y)
        additions = sum((r & y).bit_count() for r in required)
        assert hit <= P + A + (A / P) * additions
    return raw, forced


def simultaneous(covered):
    # Joint mass of a hit for every triangle named by the bit mask.
    return [sum(w for s, w in covered.items()
                if all(s & y for j, y in enumerate(TRIPLES) if t >> j & 1))
            for t in range(16)]


def cap_mass(columns, weights):
    # An overfull batch is one hit in all six columns.
    return sum((-1) ** t.bit_count() * prod(weights[c][t] for c in columns)
               for t in range(16))


def redraw_test():
    raw, modified = {}, {}
    for c in range(1 << H):
        required = [r for u, r in enumerate(PAIRS) if c >> u & 1]
        before, after = law(required)
        raw[c], modified[c] = simultaneous(before), simultaneous(after)
    # Ordinary conditioning and the proof's modified law can differ.
    before, after = law(PAIRS[:2])
    assert any(before[s] != sum(before.values()) * after[s] for s in after)
    signatures = Counter()
    for x in WORDS:
        users = [0] * H
        for u, i in enumerate(x):
            users[i] |= 1 << u
        signatures[tuple(sorted(users))] += 1
    assert len(signatures) == 203
    worst = F(1)
    for cols in signatures:
        old = cap_mass(cols, raw)
        new = cap_mass(cols, modified)
        assert 0 < P ** H * new <= old <= 1
        worst = min(worst, new)
    print(f"Redraw: {len(raw)} column cases, {len(WORDS)} words, {len(signatures)} signatures")
    print(f"Minimum modified probability of simultaneous cap five: {worst}")


def code_test():
    # A column is the bit mask of its marked ground points.
    boxes = [tuple(0 if i == j else 15 for i in range(H)) for j in range(H)]
    boxes += [tuple(1 << i for i in order) + (15, 15) for order in permutations(range(4))]
    assert len(set(boxes)) == 30 <= 2 ** H
    lists = [tuple(sum(1 << i for i, s in enumerate(box) if s & r) for r in PAIRS)
             for box in boxes]
    used = set()
    for x in WORDS:
        j = next(j for j, rows in enumerate(lists)
                 if all(rows[u] >> i & 1 for u, i in enumerate(x)))
        used.add(j)
    # The last two permutations are redundant under first-cover selection.
    assert used == set(range(28))
    tables = [v | ((v.bit_count() % 2) << 5) for v in range(32)]
    tested = 0
    for rows in lists:
        for batch in REQUESTS:
            union = 0
            for u in batch:
                union |= rows[u]
            assert union.bit_count() <= 5
            for table in range(1 << H):
                report = next(j for j, v in enumerate(tables) if (v ^ table) & union == 0)
                assert all((tables[report] ^ table) & rows[u] == 0 for u in batch)
                tested += 1
    print(f"Code: {len(used)} of {len(boxes)} boxes used, {len(tables)} reports, "
          f"{tested} box/request/table cases")

def marked_partitions(n):
    """Zero denotes deleted rows. Other blocks are in order of first use."""
    def visit(word, last):
        if len(word) == n:
            yield word
            return
        for i in range(last + 2):
            yield from visit(word + (i,), max(last, i))

    yield from visit((), 0)


def shadows(n, k, m, check_partitions=False):
    """Check the layer and correlation bounds with exact binomial tails."""
    core, big = subsets(n, k), subsets(n, m)
    h, total = len(core), len(big)
    weights = [(k+m) ** s.bit_count() * (2*n-k-m) ** (n-s.bit_count())
               for s in range(1 << n)]
    den = (2*n) ** n
    band = sum(w for s, w in enumerate(weights) if k <= s.bit_count() <= m)
    assert sum(weights) == den
    assert (den-band)*(m-k)**2 <= 2*(k+m)*den

    def mass(down):
        return sum(w for s, w in enumerate(weights) if down >> s & 1)

    principal = [sum(1 << s for s in range(1 << n) if s & y == s) for y in big]
    closure, lower, prob = [], [], []
    for fam in range(1 << total):
        down = 0
        for i, d in enumerate(principal):
            if fam >> i & 1:
                down |= d
        closure.append(down)
        lower.append(sum(1 << i for i, s in enumerate(core) if down >> s & 1))
        prob.append(mass(down))
        assert prob[-1] * total >= band * fam.bit_count()

    count = 0
    for a in range(1 << total):
        rest = ((1 << total) - 1) ^ a
        b = rest
        while True:
            joint = mass(closure[a] & closure[b])
            common = (lower[a] & lower[b]).bit_count()
            assert prob[a] * prob[b] <= den * joint
            assert h * joint <= h * (den - band) + common * den
            count += 1
            if not b:
                break
            b = (b - 1) & rest
    assert count == 3 ** total
    if not check_partitions:
        return count

    marked = 0
    for labels in marked_partitions(h):
        sizes = Counter(labels)
        z = sizes.pop(0, 0)
        cap = max(sizes.values(), default=0)
        deleted = sum(1 << i for i, c in enumerate(labels) if not c)
        groups = Counter()
        for j, y in enumerate(big):
            touched = {c for c, row in zip(labels, core) if c and row & y == row}
            if len(touched) <= 1:
                groups[next(iter(touched), 0)] |= 1 << j
        a = b = 0
        d = F(cap + z, h)
        for g in groups.values():
            assert F(g.bit_count(), total) <= d
            if a.bit_count() <= b.bit_count():
                a |= g
            else:
                b |= g
        assert not (a & b)
        assert F(abs(a.bit_count() - b.bit_count()), total) <= d
        assert (lower[a] & lower[b]) & ~deleted == 0
        uncut = F((a | b).bit_count(), total)
        tail = F(den - band, den)
        assert ((1-tail) * max(0, uncut-d) / 2) ** 2 <= tail + F(z, h)
        marked += 1
    assert marked == 877
    print(f"Deletion and grouping: {marked} marked partitions")
    return count


def first_point():
    for n, k, m in ((4, 2, 3), (5, 3, 4), (6, 3, 5)):
        rows = subsets(n, k)
        batch = [u for u in rows if u < 1 << m]
        a, b = batch[0], batch[-1]
        crossed = 0
        for order in permutations(range(n)):
            block = {u: next(j for j in order if u >> j & 1) for u in rows}
            assert max(Counter(block.values()).values()) <= comb(n-1, k-1)
            assert len({block[u] for u in batch}) > 1
            crossed += block[a] != block[b]
        assert F(crossed, prod(range(1, n+1))) == F((a ^ b).bit_count(), (a | b).bit_count())
    # Nonvacuous scale test of (3) using only ratios.
    s = 10_000
    k, r = s**3, s**2
    delta = F(4*k + 2*r, r*r)
    assert delta < 1
    assert ((F(1, 20) - F(2, s)) * (1 - delta) / 2) ** 2 > delta + F(1, s)
    print("First-point partitions and the 95% split bound at k = 10^12 passed")


if __name__ == "__main__":
    redraw_test()
    code_test()
    tests = shadows(4, 2, 3, True) + shadows(5, 2, 3) + shadows(5, 3, 4)
    print(f"Uniform layers and product correlation: {tests} disjoint family pairs")
    first_point()
