"""Balanced slice controls and edge-count tests on complete Boolean cubes."""
from itertools import combinations, product


def pack(items):
    return sum(1 << i for i in items)


def anchor():
    # Small field, affine witnesses, p = 2k. B = 3 here is a toy
    # shortage budget, independent of the asymptotic formula.
    m, k, p, b = 257, 8, 16, 3
    assert m <= 32*p and 16*p <= m
    indices = range(1, k+1)
    family = {pack({(a*i+d) % m for i in indices})
              for a in range(1, m) for d in range(m)}
    assert all(t.bit_count() == k for t in family)
    u = {i*i % m for i in range(1, 2*p+1)}
    assert len(u) == 2*p
    t = {(24*i+234) % m for i in indices}
    assert pack(t) in family and len(t-u) == b
    base, all_bits = pack(u), pack(u | t)
    assert min((w & ~base).bit_count() for w in family) == b
    candidates = [w for w in family if w & ~all_bits == 0]
    tested = []
    for width in range(1, b+1):
        needed = sorted(t-u)[:width]
        fixed = t - set(needed)
        pool = sorted(u-t)
        r = p-k+width
        left = needed + pool[width:r]
        right = pool[:width] + pool[r:2*r-width]
        assert len(set(left+right)) == 2*r and not (set(left+right) & fixed)
        wins = 0
        for assignment in product([0, 1], repeat=r):
            x = fixed | {pair[bit] for pair, bit in zip(zip(right, left), assignment)}
            word = pack(x)
            hit = any(w & ~word == 0 for w in candidates)
            signed = all(v not in x for v in right[:width])
            assert len(x) == p and hit == signed == all(assignment[:width])
            if hit:
                deleted = word ^ (1 << needed[0])
                assert all(w & ~deleted for w in candidates)
                wins += 1
            else:
                assert 0 < len(t-x) <= b
        tested.append((r, width, wins, (1 << r)-wins))
    return len(family), len(candidates), tested


def edges():
    n = 3
    words = list(range(1 << n))
    masks = [sum(1 << i for i in group) for width in range(n+1)
             for group in combinations(range(n), width)]
    indicators = [pack(y for y in words if y & a == a) for a in masks]
    universe = (1 << len(words))-1
    # Canonical monomials give every Boolean polynomial over GF(2).
    tests = 0
    for choices in product([0, 1], repeat=len(masks)):
        d = max([0]+[a.bit_count() for a, take in zip(masks, choices) if take])
        if d == 0:
            continue
        g = 0
        for take, term in zip(choices, indicators):
            if take:
                g ^= term
        adj = [[x ^ (1 << i) for x in words] for i in range(n)]
        changes = [pack(x for x in words if ((g >> x) ^ (g >> row[x])) & 1)
                   for row in adj]
        r = sum(bool(v) for v in changes)
        diff = sum(v.bit_count() for v in changes)
        assert diff * (1 << (d-1)) >= r*len(words)
        for h in range(universe+1):
            # Largest required certificate for a true word of h.
            k = 0
            for x in words:
                if h >> x & 1:
                    k = max(k, min(a.bit_count() for a in masks
                                   if all(h >> y & 1 for y in words if (x ^ y) & a == 0)))
            missed = (g & ~h).bit_count()
            leaked = (h & ~g).bit_count()
            assert diff <= 2*k*(g & h).bit_count() + 2*r*(missed+leaked)
            tests += 1
    return tests


if __name__ == "__main__":
    print("affine images, inside pool, (input bits, active, true, false)", anchor())
    print("pairs for sensitivity bound", edges())
