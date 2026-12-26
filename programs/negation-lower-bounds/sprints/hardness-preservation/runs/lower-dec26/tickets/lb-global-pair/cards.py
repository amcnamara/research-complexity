"""Small exact checks of the positive table, including absent positions."""
from itertools import combinations, product
from math import comb


def subsets(mask, n, k):
    for bits in combinations([i for i in range(n) if mask >> i & 1], k):
        yield sum(1 << i for i in bits)


def residues(x, weights, q):
    return sum(w for i, w in enumerate(weights) if x >> i & 1) % q


def table(x, flags, t, weights, q):
    # At each occupied state aggregate the bitwise ORs of both polarities.
    states = {(0, 0): (0, 0)}
    for i, w in enumerate(weights):
        after = {}

        def push(key, pos, neg):
            left, right = after.get(key, (0, 0))
            after[key] = left | pos, right | neg

        bit = 1 << i
        for (count, label), (pos, neg) in states.items():
            if x & bit and count < t:
                push((count+1, (label+w) % q), pos | bit, neg)
            if flags & bit:
                push((count, label), pos, neg | bit)
        states = after
    return {a: rails for (k, a), rails in states.items() if k == t}


def controls():
    checks = collisions = unique = 0
    for n in range(1, 6):
        full = (1 << n) - 1
        for pattern in product(range(3), repeat=n):
            x = sum(1 << i for i, a in enumerate(pattern) if a)
            active = sum(1 << i for i, a in enumerate(pattern) if a == 2)
            # Labelled absences always retain the choice to omit the bit.
            flags = (full ^ x) | active
            for t in range(x.bit_count() + 1):
                d = x.bit_count() - t
                drops = list(subsets(active, n, d))
                assert len(drops) == comb(active.bit_count(), d)
                q = 1 + len(drops)**2
                for w in ([0]*n, [1 << i for i in range(n)], [(i+1)**2 for i in range(n)]):
                    out = table(x, flags, t, w, q)
                    direct = {}
                    for discard in drops:
                        z = x ^ discard
                        a = residues(z, w, q)
                        assert (a + residues(discard, w, q)) % q == residues(x, w, q)
                        pos, neg = direct.get(a, (0, 0))
                        direct[a] = (pos | z, neg | (full ^ z))
                    assert out == direct
                    checks += 1
                    if len(out) == len(drops):
                        assert all(pos ^ neg == full for pos, neg in out.values())
                        unique += 1
                    else:
                        assert any(pos & neg for pos, neg in out.values())
                        collisions += 1
    return checks, unique, collisions


if __name__ == "__main__":
    print("tables, injective, colliding:", controls())
