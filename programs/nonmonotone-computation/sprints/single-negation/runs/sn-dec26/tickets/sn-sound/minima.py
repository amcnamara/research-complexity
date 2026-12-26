"""Enumerate the fixed-block argument for every upper answer on a two by two block."""
from itertools import permutations, product
from math import factorial


def bit(m, i, j):
    return 1 << (m * i + j)


def matching(m, perm):
    return sum(bit(m, i, j) for i, j in enumerate(perm))


def test(m):
    tests = [matching(m, p) for p in permutations(range(m))]
    identity = tests[0]
    rows = [sum(bit(m, i, j) for j in range(m)) for i in range(m)]
    cols = [sum(bit(m, i, j) for i in range(m)) for j in range(m)]
    missed = 0
    for x in range(1 << (m * m)):
        d = all(x & a for a in rows)
        c = any((x & a).bit_count() >= 2 for a in rows + cols)
        g = c or x & identity == identity
        f = d and (c or not g)
        assert f == bool(d and x & ~identity)
        assert bool(f and not c) == (x in tests[1:])
        missed += f and not c
    assert missed == factorial(m) - 1
    return 1 << (m * m)


def block():
    k, m = 2, 6
    bits = [bit(m, i, j) for i, j in product(range(k), repeat=2)]
    words = [sum(b for i, b in enumerate(bits) if s & (1 << i)) for s in range(16)]
    rows = [sum(bit(m, i, j) for j in range(k)) for i in range(k)]
    ok = [s for s, x in enumerate(words) if all(x & r for r in rows)]
    small_pm = [matching(k, p) for p in permutations(range(k))]
    yes = [s for s in ok if any(s & p == p for p in small_pm)]
    optional = [s for s in ok if s not in yes]
    all_pm = [matching(m, p) for p in permutations(range(m))]
    seen = {}
    cases = 0
    for pi in permutations(range(k, m)):
        if pi == tuple(range(k, m)):
            continue
        outside = sum(bit(m, k + i, j) for i, j in enumerate(pi))
        for s, x in enumerate(words):
            assert (s in yes) == any((outside | x) & p == p for p in all_pm)
        for choices in product((0, 1), repeat=len(optional)):
            accepted = set(yes) | {s for s, z in zip(optional, choices) if z}
            if any(s & t == s and t not in accepted for s in accepted for t in range(16)):
                continue
            cases += 1
            if accepted == set(yes):
                continue
            bad = min(accepted - set(yes), key=int.bit_count)
            assert not any(s != bad and s & bad == s for s in accepted)
            witness = outside | words[bad]
            assert not any(witness & p == p for p in all_pm)
            assert seen.setdefault(witness, pi) == pi
    return cases, len(seen)


if __name__ == "__main__":
    print("full words through side four", sum(test(n) for n in range(2, 5)))
    print("monotone restrictions, distinct chosen exceptions", *block())
