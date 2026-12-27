"""Reproduce the cut matrices and their cycle factors, including neutral cycles."""
from collections import Counter
from itertools import product

from cuts import physical


def score(w, i, r):
    if w[i] != 2:
        return -1
    k = 0
    while k < r and not w[i+1+k]:
        k += 1
    return k


def selected(w):
    r = len(w)//8
    if not r:
        return True
    c = score(w, 3*r, r)
    return (all(score(w, j, r) <= c for j in range(3*r))
            or all(score(w, j, r) <= c for j in range(3*r+1, 6*r+1)))


def block(w, g):
    # One prefix of the departing word, no initialized second scan.
    n = len(w)
    new = ()
    for i, a in enumerate(w):
        surviving = w[i+1:] + new
        p = next((d for d in reversed(surviving) if d), 0)
        new += ((a+(p == g)) % 4,)
        v = w[i+1:] + new
        if selected(v):
            return v, i+1, new.count(g) % 3
    raise AssertionError("missed first return")


def factors(arcs, lifted):
    # A weight-t edge carries X^t. Each determinant is recorded by
    # multiplicities of its factors 1-X^m, both with and without durations.
    done, durations, plain = set(), Counter(), Counter()
    sheets = 3 if lifted else 1
    for w in arcs:
        for a in range(sheets):
            if (w, a) in done:
                continue
            v, j, length, count = w, a, 0, 0
            while (v, j) not in done:
                done.add((v, j))
                v, t, residue = arcs[v]
                j = (j+residue) % sheets
                length += t
                count += 1
            assert (w, a) == (v, j)
            durations[length] += 1
            plain[count] += 1
    assert len(done) == len(arcs)*sheets
    return durations, plain


def check(n, g):
    arcs = {w: block(w, g) for w in product(range(4), repeat=n) if selected(w)}
    assert set(arcs) == {v for v, _, _ in arcs.values()}
    assert sum(t for _, t, _ in arcs.values()) == 4**n
    base, lift = factors(arcs, False), factors(arcs, True)

    # Compare with the single physical trajectory only after the matrices.
    seed = (0,)*(n-1)+(g,)
    x = seed
    length = count = 0
    while True:
        count += x in arcs
        prev = x
        x = physical(x, g)
        length += 1
        if x == seed:
            assert prev == (g,)+(0,)*(n-1)
            break
        assert length < 4**n

    for k, b, l in zip((length, count), base, lift):
        # Compare the two polynomial products after cross multiplication.
        assert b+b+b+Counter([3*k]) == l+Counter([k]*3)
    print(n, g, len(arcs), count, length, max(t for _, t, _ in arcs.values()))


if __name__ == "__main__":
    print("width trigger selected productive physical max_duration")
    for n in range(2, 9):
        for g in (1, 2, 3):
            check(n, g)
