"""Exact backward witnesses for a branching family with variable residual sizes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def parts(e):
    for j in range(len(e)+1):
        for b in combinations(sorted(e), j):
            yield frozenset(b)


def link_mass(law):
    weights = Counter()
    for e, w in law.items():
        for b in parts(e):
            weights[b] += w
    return weights


def check(branches):
    kappa = 3
    original = {frozenset(((0, c), (1, i), (2+i, j), (5+j, t)))
                for c, i, j, t in product(range(branches), range(3), range(3), range(3))}
    original.update(frozenset(((0, c), (8, 1))) for c in range(branches))
    family = {e: {frozenset(): Fraction(1)} for e in original}
    depth = {e: 0 for e in family}
    promotions = tests = 0
    for r in range(4, 0, -1):
        while True:
            fans = Counter(b for e in family if len(e) == r for b in parts(e) if b != e)
            ok = [b for b, v in fans.items() if v >= kappa**(r-len(b))]
            if not ok:
                break
            c = min(ok, key=lambda b: (-len(b), sorted(b)))
            old = [e for e in family if c < e and len(e) == r]
            delta = {e-c: Fraction(1, len(old)) for e in old}
            assert all(w*kappa**len(b) <= 1 for b, w in link_mass(delta).items())
            composed = Counter()
            for e in old:
                for extra, w in family[e].items():
                    assert not e & extra and (e | extra) in original
                    composed[(e-c) | extra] += w / len(old)
            assert sum(composed.values()) == 1
            worst = max(w*kappa**len(b) for e in old for b, w in link_mass(family[e]).items())
            for b, w in link_mass(composed).items():
                tests += 1
                assert w*kappa**len(b) <= worst * 2**len(b)
            depth[c] = 1 + max(depth[e] for e in old)
            family = {e: law for e, law in family.items() if not c <= e}
            family[c] = composed
            promotions += 1
    assert len(family) == 1
    c, = family
    assert (not c) == (branches == kappa)
    assert depth[c] >= 3
    assert len(set(map(len, family[c]))) > 1
    charged = avoids = total = 0
    # Four possible names on each field. An out-of-range name witnesses misses.
    for y in product(range(4), range(4), *([range(2, 4)]*6), range(2)):
        literals = frozenset(enumerate(y))
        total += 1
        hits = any(e <= literals for e in original)
        if not hits:
            avoids += 1
        for center, law in family.items():
            if center <= literals:
                assert all((center | s) in original for s in law)
                if not hits:
                    assert all(not s <= literals for s in law)
                    charged += 1
            else:
                assert not hits
    assert 0 < charged <= avoids < total
    return promotions, tests, total, avoids, charged


if __name__ == "__main__":
    for b in (1, 3):
        print("branches", b, "promotions, link tests, words, avoiders, charged", check(b))
