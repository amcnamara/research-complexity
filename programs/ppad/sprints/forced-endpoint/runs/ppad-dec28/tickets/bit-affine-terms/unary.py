"""Exact finite checks for unary.md. No input instances or search interface."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

I = range(4)
bits = range(8)
live = [2*j + int(j == 3) for j in I]  # q(j) on two bits
dead = [x ^ 1 for x in live]


def chi(lam, x):
    return 1 - 2*((lam & x).bit_count() % 2)


def mean(lam):
    return Q(sum(chi(lam, x) for x in dead), 4)


def corrected(lam, j, later):
    # Use a block of TWO even at n=4 to test a nontrivial interpolation.
    # Solve the Gram system on {0, later} explicitly.
    if not later:
        correction = mean(lam)
    else:
        t = mean(later)
        v = chi(later, live[j])
        a, b = (1-t*v)/(1-t*t), (v-t)/(1-t*t)
        assert a+b*t == 1 and a*t+b == v
        correction = a*mean(lam) + b*mean(lam ^ later)
    return chi(lam, live[j])-correction


def two_rows(j, k):
    values = {(l, r): corrected(l, j, r)*corrected(r, k, 0)
              for l, r in product(bits, repeat=2)}
    assert all(not val for (l, r), val in values.items() if not l or not r or l == r)
    mu = {}
    for x, y in product(bits, repeat=2):
        v = sum(chi(l, x)*chi(r, y)*a for (l, r), a in values.items())/64
        if v:
            mu[x, y] = v
            if x in live:
                assert x == live[j] and (y == live[k] or y in dead)
    assert mu[live[j], live[k]] == 1 and sum(mu.values()) == 0
    return mu


def check_tails(pi, sig, names, red):
    # Eliminate the forced zero coordinates of a tail. The remaining
    # vector has four A and four C bits. None of the 256 vectors is omitted.
    def nxt(x):
        a = [x >> i & 1 for i in I]
        c = [x >> (4+i) & 1 for i in I]
        w = [0]*8
        for j, k in zip(pi, sig, strict=True):
            w[live[j]] = c[k]
        return (sum(w[z] << i for i, z in enumerate(names))
                + sum(a[(i+1) % 4] << (4+k) for i, k in enumerate(sig)))
    tails = [x for x in range(256) if x == nxt(x)]
    if red:
        assert tails == [0, 255]
    else:
        assert not any(x & 1 for x in tails)
    return len(tails)


def exact():
    parts = {(j, k): two_rows(j, k) for j, k in permutations(I, 2)}
    pi = (1, 3, 2, 0)
    sig = (2, 3, 0, 1)
    sizes = set()
    for a, b in product(parts[pi[:2]], parts[pi[2:]]):
        word = a+b
        red = word == tuple(live[j] for j in pi)
        if not red:
            sizes.add(check_tails(pi, sig, word, red))
    assert 1 in sizes and max(sizes) > 1
    for p, s in product(permutations(I), repeat=2):
        check_tails(p, s, [live[j] for j in p], True)
    print("12 ordered pair inversions, 576 red cycles, blue tail counts", sorted(sizes))


def extract():
    # Exact sign expansion for two permutations, including repeated
    # row frequencies across blocks. Neither sign matrix need be Walsh.
    seed = 20261229

    def signs():
        nonlocal seed
        seed = (1664525*seed+1013904223) % 2**32
        return [[1 - 2*((seed >> (4*i+j)) & 1) for j in I] for i in I]

    nonzero = 0
    for freq in [(1, 2, 1, 2), (4, 1, 3, 5), (7, 3, 5, 4), (6, 2, 7, 1)]:
        u = [[corrected(l, j, freq[i+1] if i % 2 == 0 else 0)
              for j in I] for i, l in enumerate(freq)]
        v, z = signs(), signs()
        direct = sum(prod(u[i][p[i]]*v[p[i]][s[i]]*z[s[i]][i] for i in I)
                     for p, s in product(permutations(I), repeat=2))
        expanded = sum(prod(r)*prod(t)*prod(
            sum(u[i][j]*r[j]*v[j][k]*t[k]*z[k][i] for j in I for k in I) for i in I)
            for r, t in product(product([-1, 1], repeat=4), repeat=2))
        assert expanded == 256*direct
        nonzero += bool(direct)
    assert nonzero
    print("four double sign extractions, nonzero", nonzero)


def unused():
    # n=2, four candidate live rows, two unused. Exhaust all injection,
    # failure and frequency patterns. First sum over the unused wiring.
    count = vanish = 0
    for j in permutations(I, 2):
        free = [i for i in I if i not in j]
        for mask in range(16):
            fixed = (1 << j[0])  # live copies point to the next position
            phase = sum(chi(mask, fixed | (x << free[0]) | (y << free[1]))
                        for x, y in product(range(2), repeat=2))
            hits = all(not (mask >> k & 1) for k in free)
            assert phase == (4*chi(mask, fixed) if hits else 0)
            vanish += not hits
            for failed in range(4):
                tails = [t for t in range(4) if all((t >> i & 1) == (
                    0 if (failed >> i & 1) else (t >> (1-i) & 1)) for i in range(2))]
                assert tails == ([0] if failed else [0, 3])
                for l in product(bits, repeat=2):
                    choices = [dead if (failed >> i & 1) else [live[j[i]]] for i in range(2)]
                    expected = phase * prod(mean(l[i]) if (failed >> i & 1)
                                            else chi(l[i], live[j[i]]) for i in range(2))
                    assert expected * prod(map(len, choices)) == phase * sum(
                        chi(l[0], x)*chi(l[1], y) for x, y in product(*choices))
                    count += 1
    print("fixed-pattern character means", count, "unused-row cancellations", vanish)


if __name__ == "__main__":
    exact()
    extract()
    unused()
