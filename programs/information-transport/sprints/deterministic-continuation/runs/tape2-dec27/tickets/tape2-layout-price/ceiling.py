"""Finite checks for the catalogue-only comparison in ceiling.md."""
from itertools import combinations, product
from random import Random

from price import encode


def powers():
    cases = 0
    for b in range(1, 55):
        for q in range(1, 19):
            for blocks in range(1, 7):
                a = b*q//(q+1)
                assert a*(q+1) <= b*q
                assert (1 << blocks)*a**(q*blocks) <= b**(q*blocks)
                assert ((1 << blocks)-1)*a**(q*blocks) < b**(q*blocks)
                cases += 1
    print("block bounds", cases)


def oriented():
    tested = 0
    pairs = [(a, b) for a in range(4) for b in range(4) if a != b]
    for pattern in product((False, True), repeat=len(pairs)):
        ordered = [e for e, ok in zip(pairs, pattern) if ok]
        support = {tuple(sorted(e)) for e in ordered}
        for k in (2, 4):
            if 2*len(ordered) < k*(k-1):
                continue
            q = 4*16//(k*k)
            assert 2*len(support) >= len(ordered)
            assert (6-len(support))*(q+1) <= 6*q
            tested += 1
    print("large ordered relations", tested)


def probes():
    # Read all but one distinct slot of an unsorted edge list.
    possible = list(combinations(range(5), 2))
    tests = 0
    for catalogue in combinations(possible, 4):
        for unknown in range(len(catalogue)):
            for target in possible:
                if target in catalogue:
                    continue
                alternative = list(catalogue)
                alternative[unknown] = target
                assert len(set(alternative)) == len(catalogue)
                assert target in alternative
                assert all(alternative[i] == e for i, e in enumerate(catalogue) if i != unknown)
                tests += 1
    print("indistinguishable list replacements", tests)


def joint():
    rng = Random(786)
    p, r = 12, 2
    m, k, rho = p+r, 1 << (p-1), 512
    v, y = 1 << m, rho << (2*r)
    h = (4*rho).bit_length()-1
    q, s = 4*(v//k)**2, rho//128
    assert q*s == y//8 and h < p
    # Baseline contains all distinct pairs with the same first m-1 bits.
    base = {(a, a+1) for a in range(0, v, 2)}
    # Take a smaller baseline to fit the explicit budget for all words.
    base = {e for e in base if e[0] < v//8}
    # Fifteen complete oriented triangles on candidate sets, all free
    # of baseline edges. A random ordered list must hit all fifteen.
    sets = [set(rng.sample(range(v//8, v), k)) for _ in range((1 << s)-1)]
    extra = [tuple(sorted(rng.sample(range(v), 2))) for _ in range(q*s)]
    assert all(any(a in chosen and b in chosen for a, b in extra) for chosen in sets)
    edges = base | set(extra)
    assert 2*len(edges) <= y
    # Simultaneously find an unlisted clean-bucket square.
    for _ in range(1000):
        seed = rng.randrange(1 << (m+r-1))
        c = {encode(x, p, r, seed) for x in range(1 << p)}
        hits = [(a, b) for a, b in edges if a in c and b in c]
        if len(hits) <= rho:
            break
    else:
        raise AssertionError("no parent in finite sample")
    dirty = {u >> (m-h) for a, b in hits for u in (a, b)}
    d = {a for a in c if a >> (m-h) not in dirty}
    assert len(d) >= k
    assert all(not ((a in d and b in c) or (b in d and a in c)) for a, b in edges)
    assert all(not chosen <= d for chosen in sets)
    print("comparison edges, tested triangles, retained tags", len(edges), len(sets), len(d))


if __name__ == "__main__":
    powers()
    oriented()
    probes()
    joint()
