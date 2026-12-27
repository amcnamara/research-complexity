"""Exact tests for the replicated cube. Run python3 -B check.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def geometry(d, r, h):
    """The first h mod n groups have one extra row."""
    n = 1 << d
    assert h >= n
    vertices = range(n)
    groups = [tuple(range(v, h, n)) for v in vertices]
    assert 1 <= min(map(len, groups)) <= max(map(len, groups)) <= F(2*h, n)
    balls = [sum(1 << v for v in vertices if (c ^ v).bit_count() <= r) for c in vertices]
    batches = set()
    transversals = list(product(*groups))
    for c, ball in enumerate(balls):
        active = [v for v in vertices if ball & (1 << v)]
        seen = {tuple(t[v] for v in active) for t in transversals}
        assert seen == set(product(*(groups[v] for v in active)))
        assert all(len(s) == balls[c].bit_count() <= n for s in seen)
        batches.update(tuple(sorted(s)) for s in seen)
    shadow = {p for s in batches for p in combinations(s, 2)}
    intended = {(u, v) for u, v in combinations(range(h), 2)
                if 0 < ((u % n) ^ (v % n)).bit_count() <= 2*r}
    assert shadow == intended
    return groups, balls, transversals, sorted(shadow)


def supports(d, r, h):
    groups, balls, transversals, _ = geometry(d, r, h)
    n, count = len(groups), len(transversals)
    # A rational upper bound on exp(r^2/d) from exp(t) <= (1-t/k)^(-k).
    steps = 64
    rate = (1-F(r*r, d*steps))**(-steps)
    strict, failed, cases = 0, 0, 0
    for rows in range(1 << h):
        # One global support of a table column. All transversals equiprobable.
        selected = [sum(1 << v for v, u in enumerate(t) if rows & (1 << u))
                    for t in transversals]
        sizes = [a.bit_count() for a in selected]
        total = sum(sizes)
        assert 2*h*total >= rows.bit_count()*count*n
        missed = [0]*count
        hits = [sum(bool(a & (1 << v)) for a in selected) for v in range(n)]
        for ball in balls:
            avoid = [int(a & ball == 0) for a in selected]
            for j, miss in enumerate(avoid):
                missed[j] += miss
            joint = sum(x*y for x, y in zip(sizes, avoid))
            unique = sum((a & ball).bit_count() == 1 for a in selected)
            erased_sum = 0
            for v in range(n):
                other = ball & ~(1 << v)
                erased = [int(a & other == 0) for a in selected]
                active = sum(m for a, m in zip(selected, erased) if a & (1 << v))
                assert count*active == hits[v]*sum(erased)
                erased_sum += active
            assert erased_sum == joint + unique
            assert total*sum(avoid) <= count*(joint+unique)
            strict += total*sum(avoid) > count*joint
            cases += 1
        assert all(x*y*rate <= n*n for x, y in zip(sizes, missed))
        joint_all = sum(x*y for x, y in zip(sizes, missed))
        assert total*sum(missed) <= count*(joint_all+n*count)
        failed += total*sum(missed) > count*joint_all
        f = F(rows.bit_count(), h)
        p = F(sum(missed), n*count)
        assert f*p <= 2*(1/rate+F(1, n))
    return 1 << h, failed, cases, strict


def words(h):
    """All equality patterns of h entries as disjoint masks of row positions."""
    if not h:
        yield ()
        return
    bit = 1 << (h-1)
    for prefix in words(h-1):
        for j, group in enumerate(prefix):
            yield prefix[:j] + (group | bit,) + prefix[j+1:]
        yield prefix + (bit,)

def pair_law():
    """Three projection choices, two blocks, fair independent block marks."""
    d, r, h = 3, 1, 9
    groups, _, _, pairs = geometry(d, r, h)
    pairs += [(u, u) for u in range(h)]
    partitions = []
    for j in range(d):
        labels = [(u % len(groups)) >> j & 1 for u in range(h)]
        blocks = [sum(1 << u for u in range(h) if labels[u] == t) for t in (0, 1)]
        partitions.append((labels, blocks))
    b = max(block.bit_count() for _, blocks in partitions for block in blocks)
    split = [sum(labels[u] != labels[v] for labels, _ in partitions) for u, v in pairs]
    assert b == 5 and max(split) <= 2*r
    # For each possible set of rows asking for a column, tabulate the
    # probability numerators over d*4 equally likely projection and mark draws.
    hit = []
    forced = []
    for required in range(1 << h):
        seen = [0]*len(pairs)
        first = [0]*h
        for labels, blocks in partitions:
            must = sum(1 << t for t, block in enumerate(blocks) if block & required)
            marked = Counter(raw | must for raw in range(4))
            for pattern in range(4):
                # Ordinary mass of covering patterns dominates forced mass
                # times (1/2)^number_of_rows, including all duplicate hits.
                assert marked[pattern] <= (1 << required.bit_count()) * (pattern & must == must)
                if marked[pattern]:
                    assert all(pattern & (1 << labels[u]) for u in range(h)
                               if required & (1 << u))
            for u in range(h):
                first[u] += bool(must & (1 << labels[u]))
            for j, (u, v) in enumerate(pairs):
                sides = (1 << labels[u]) | (1 << labels[v])
                seen[j] += sum(cnt for pat, cnt in marked.items() if pat & sides)
        for j, (u, _) in enumerate(pairs):
            assert seen[j] <= 2*d + 4*(split[j]+first[u])
        hit.append(seen)
        forced.append(first)

    patterns = represented = 0
    for partition in words(h):
        columns = partition + (0,)*(h-len(partition))
        patterns += 1
        represented += factorial(h)//factorial(h-len(partition))
        extras = [sum(forced[m][u] for m in columns) for u in range(h)]
        assert max(extras) <= d*b
        for j, (u, _) in enumerate(pairs):
            actual = sum(hit[m][j] for m in columns)
            assert actual <= 2*d*h + 4*(h*split[j]+extras[u])
    assert patterns == 21147 and represented == h**h
    print(f"Pairs: {patterns} equality patterns represent {represented} words, "
          f"{len(pairs)} demands, {patterns*len(pairs)} mean checks")


def scale():
    # Take s = n = 2^(128^3) and any h >= n. Bound the terms symbolically.
    m, k = 128, 7
    d, r = m**3, m**2
    assert d >= 64 and 2**k == m and r*r == m*d and d >= 2*m+2
    assert 2**(2*m+2) == 4*4**m  # n >= 4 e^m since e < 4
    # The logarithm inequalities use e^0.7 > 2 and e^0.5 < 2.
    assert sum(F(7, 10)**i/factorial(i) for i in range(5)) > 2
    lower = 1 - F(27, 10*m)
    # ln h <= sqrt(h), 1/sqrt(h) <= 2^-32. The common decoder costs
    # at most 2 sqrt(h) + 3 bits by ln 2 > 1/2. Include one rounding bit.
    z = F(1, 2**32)
    assert 8*z < 1 and 2*z <= F(1, 2**15)**2
    upper = F(1, 2) + 4*z + F(2*r*k, d) + F(2, 2**k) + F(1, 2**15) + 2*z + 4*z*z
    assert lower > F(9789, 10000) and upper < F(6251, 10000)
    assert lower-upper > F(3538, 10000)
    print("m=128: Q_B/h > 0.9789, Q_P/h < 0.6251, gap/h > 0.3538")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this replay")
    rows = [supports(*args) for args in [(2, 1, 7), (2, 1, 8), (3, 1, 10), (3, 2, 11)]]
    count, failed, cases, strict = map(sum, zip(*rows))
    assert failed and strict
    print(f"Supports: {count}, correction needed in {failed} averaged cases")
    print(f"Centers: {cases}, correction needed in {strict} individual cases")
    pair_law()
    scale()


if __name__ == "__main__":
    main()
