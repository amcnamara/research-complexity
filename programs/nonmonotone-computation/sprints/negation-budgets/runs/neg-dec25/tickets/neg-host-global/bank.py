"""Finite controls for the two sweeps and for face trimming. Python 3.10+."""
from itertools import combinations, combinations_with_replacement
from math import comb, prod


def sub(v):
    x = v
    while True:
        yield x
        if not x:
            break
        x = (x - 1) & v


def bits(v):
    while v:
        yield v & -v
        v &= v - 1


def subsets(n, q):
    return sum(comb(n, i) for i in range(1 + min(q, n)))


def rank(signals):
    # A saturated chain suffices, even when several signals can fall at once.
    r = [0] * len(signals)
    for y in range(1, len(r)):
        r[y] = max(r[y ^ i] + bool(signals[y ^ i] & ~signals[y])
                   for i in bits(y))
    return r


def unguarded(top, masks):
    return [sum(1 << j for j, d in enumerate(masks) if not x & d)
            for x in range(top + 1)]


def unions(masks):
    family = {0}
    for d in masks:
        family |= {x | d for x in family}
    return family


def vc_dimension(top, family):
    return max(w.bit_count() for w in sub(top)
               if {u & w for u in family} == set(sub(w)))


def small():
    n, top = 3, 7
    count = 0
    for ids in range(1 << top):
        family = [i.bit_length() for i in bits(ids)]
        sets = unions(family)
        r = rank(unguarded(top, family))
        assert vc_dimension(top, sets) <= r[top]
        assert len(sets) <= subsets(n, r[top])
        for x in sub(top):
            actual = {d for d in family if not d & x}
            table = [(x & ~u, {d for d in family if not d & ~u}) for u in sets]
            assert (x, actual) in table
            assert all(all(not d & y for d in stated) for y, stated in table)
        count += 1
    return count


def local():
    # Exact least w for each Boolean table in the Near hypothesis. The width
    # is taken over subfaces, not just the interval up to the global top.
    top = 7
    faces = [(x, t, [x | a for a in sub(t ^ x)])
             for t in sub(top) for x in sub(t)]
    tables = [[(f >> x) & 1 for x in range(top + 1)] for f in range(256)]
    widths = []
    for h in tables:
        w = 0
        for x, t, face in faces:
            if h[x] and any(not h[y] for y in face):
                w = max(w, min((t ^ u).bit_count() for u in face for v in face
                               if not u & ~v and h[u] and not h[v]))
        support = sum(i for i in bits(top) if any(h[x] != h[x ^ i] for x in sub(top)))
        assert w <= support.bit_count()
        widths.append(w)
    pairs = cases = 0
    for i, j in combinations_with_replacement(range(256), 2):
        sig = [a | (b << 1) for a, b in zip(tables[i], tables[j])]
        r = rank(sig)
        w = max(widths[i], widths[j])
        for x, t, face in faces:
            limit = w * (r[t] - r[x])
            assert any((t ^ u).bit_count() <= limit and
                       all(not sig[x] & ~sig[y] for y in face if not y & ~u)
                       for u in face)
            cases += 1
        pairs += 1
    # One sign suffices for this antitone threshold, though its upper
    # ideals treated as separate wires would pay for all three variables.
    h = [int(x.bit_count() <= 2) for x in range(8)]
    signs = unguarded(7, [1, 2, 4])
    assert h == list(map(int, map(bool, signs)))
    assert rank(h)[-1] == 1 and rank(signs)[-1] == 3
    return pairs, cases


def joint(blocks, width, features, families_in):
    top = sum(blocks)
    loc = [features(x) for x in range(top + 1)]
    cases = terms = strict = 0
    for ds in families_in:
        bank = unguarded(top, ds)
        sig = [(a << 2) | b for a, b in zip(bank, loc)]
        r = rank(sig)
        cap = r[top]
        old = prev = 0
        charges, families, quotas, prices = [], [], [], []
        for block in blocks:
            n = block.bit_count()
            future = top ^ (old | block)
            # Ascending through full blocks with earlier blocks empty.
            q = r[future | block] - r[future]
            pure = unions(d & block for d in ds if d & block and not d & future)
            assert len(pure) <= subsets(n, q)
            charges.append(q)
            families.append(len(pure))
            # Earlier blocks now fixed to accepted values. Local output OR.
            yes = [prev | x | future for x in sub(block) if x]
            low = min(yes, key=r.__getitem__)
            budget = r[prev | block | future] - r[low]
            quotas.append(budget)
            costs = [d for d in sub(block) if d.bit_count() <= width * budget]
            prices.append(len(costs))
            candidates = {block & ~(u | d) for u in pure for d in costs}
            strict += len(candidates) < 2**n
            for x in sub(block):
                a = prev | x | future
                hit = False
                for t in candidates:
                    z = x & t
                    y = prev | z | future
                    safe = sig[y]
                    for ext in sub(t ^ z):
                        safe &= sig[y | ext]
                    assert not safe & ~sig[y]
                    hit |= z == x and safe == sig[a]
                    terms += 1
                if x:
                    assert hit
            old |= block
            prev = low & old
        assert sum(charges) <= cap and sum(quotas) <= cap
        assert prod(families) <= subsets(top.bit_count(), cap)
        assert prod(prices) <= subsets(top.bit_count(), width * cap)
        cases += 1
    assert strict
    return cases, terms, strict


def global_cuts():
    top = 7
    # Check the exact same-rank cover and its irredundancy against each
    # monotone Boolean one-bit rank and monotone output.
    monotone = [[(f >> x) & 1 for x in range(8)] for f in range(256)
                if all(((f >> x) & 1) <= ((f >> (x | i)) & 1)
                       for x in sub(top) for i in bits(top ^ x))]
    checks = 0
    for r in monotone:
        for g in monotone:
            tops = [x for x in sub(top) if g[x] and
                    all(r[x | i] > r[x] for i in bits(top ^ x))]
            for x in sub(top):
                parts = [u for u in tops if 2*r[x & u] + g[x & u] >= 2*r[u]+1]
                assert bool(parts) == bool(g[x])
                if x in tops:
                    # Only x covers itself by the order-and-rank rule.
                    assert [u for u in tops if not x & ~u and r[x] == r[u]] == [x]
                checks += 1
    return checks


if __name__ == "__main__":
    print("pure families", small())
    print("local pairs and faces", *local())
    # All four-bit support families, plus a guarded single absence.
    all_four = ([i.bit_length() for i in bits(ids)] for ids in range(1 << 15))
    print("four-bit families, terms, proper covers", *joint(
        (3, 12), 1, lambda x: int(bool(x & 5) and not x & 8), all_four))
    # Every pair of nonempty six-bit masks, a guarded joint absence and a parity.
    print("six-bit families, terms, proper covers", *joint(
        (7, 56), 2, lambda x: int(bool(x & 5) and not x & 10) |
        ((x & 6).bit_count() % 2 << 1), combinations(range(1, 64), 2)))
    print("cut comparisons", global_cuts())
