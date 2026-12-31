"""Finite checks for the repeated-sign obstruction. Prescribed faces only."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def rank(rows):
    basis = {}
    for row in rows:
        r = [Fraction(x) for x in row]
        for j in range(len(r)):
            if not r[j]:
                continue
            if j not in basis:
                basis[j] = [a/r[j] for a in r]
                break
            r = [a-r[j]*b for a, b in zip(r, basis[j])]
    return len(basis)


def signs(b):
    return [(1,)+s for s in product((-1, 1), repeat=b-1)]


def words(t, s):
    return [tuple(int(e*h > 0) for e in spin for h in s)
            for spin in product((-1, 1), repeat=t) if sum(e == 1 for e in spin) <= 2]


def ray(x):
    return (1,)+tuple(-v for v in x)+tuple(-a*b for a, b in combinations(x, 2))


def projections(t, b):
    # Verify independence of whole ray families for every independent sample.
    r = 1+t+comb(t, 2)
    patterns = signs(b)
    rows = {s: [ray(x) for x in words(t, s)] for s in patterns}
    tested = 0
    for k in range(1, b+1):
        for block in combinations(patterns, k):
            if rank(block) < k:
                continue
            assert rank([row for s in block for row in rows[s]]) == k*r
            tested += 1
    print("independent samples", t, b, tested, "rays per face", r)


def avoidance():
    # Arbitrary correction line, ranks at most one for caught rows in a good face.
    b, t = 6, 2
    patterns = signs(b)
    W = [[ray(x) for x in words(t, s)] for s in patterns]
    lines = [W[0][0], W[1][1], W[2][2]]
    hits = 0
    for rows in W:
        meet = False
        for v, u in product(lines, repeat=2):
            # Intersection of the true row span with this dictionary sum.
            if rank(rows+[v, u]) < len(rows)+rank([v, u]):
                meet = True
        if meet:
            hits += 1
        else:
            # With a correction chosen adaptively, one row is always catchable.
            for i, v in enumerate(rows):
                corr = [a-bb for a, bb in zip(v, lines[i % len(lines)])]
                assert rank([corr, lines[i % len(lines)], v]) == 2
                for j, u in enumerate(rows):
                    if j != i:
                        assert all(rank([corr, w, u]) == 3 for w in lines)
    assert hits <= len(lines)**2 * 2 < len(patterns)
    print("exceptional faces", hits, "of", len(patterns))


def energy(bits, edges):
    return -sum(int(bits[i] != bits[j]) if equal else int(bits[i] == bits[j])
                for i, j, equal in edges)


def patches(t, b):
    assert b >= 4
    n = t*b
    pairs = list(combinations(range(n), 2))
    entries = [(i,) for i in range(n)]+pairs
    total = strict = contacts = 0
    for s in signs(b):
        for bad in (False, True):
            edges = [(q*b, q*b+i, (s[i] > 0) != (bad and q == 0 and i == 1))
                     for q in range(t) for i in range(1, b)]
            if bad:
                edges.extend((1, j, s[1] == s[j]) for j in (2, 3))
            # Write penalties as integer linear forms with constants removed.
            w = dict.fromkeys(entries, 0)
            a = -int(bad)
            for i, j, same in edges:
                w[i,] += -1 if same else 1
                w[j,] += -1 if same else 1
                w[i, j] += 2 if same else -2
                a += int(not same)
            for x in product((0, 1), repeat=n):
                winner = all((x[q*b+i] == x[q*b]) == (s[i] > 0)
                             for q in range(t) for i in range(1, b))
                assert energy(x, edges) <= -int(bad)
                assert (energy(x, edges) == -int(bad)) == winner
                total += 1
            z = [abs(w[0, 1])]+[w[0, i] for i in range(1, b)]
            for spin in product((-1, 1), repeat=t):
                if sum(e == 1 for e in spin) > 2:
                    continue
                x = tuple(int(e*h > 0) for e in spin for h in s)
                delta = -a
                for entry in entries:
                    score = sum(spin[i//b]*z[i % b] for i in entry)
                    gap = (b+2)*(2*score-(2*len(entry)-1)*z[0])
                    assert gap*(gap+w[entry]) > 0
                    if not bad:
                        assert (gap > 0) == all(x[i] for i in entry)
                    delta += max(0, gap+w[entry])-max(0, gap)
                    strict += 2
                if bad:
                    assert delta < 0
                else:
                    assert delta == 0
                    contacts += 1
    print("patches", t, b, "scores", total, "strict arms", strict,
          "ties and misses each", contacts)


if __name__ == "__main__":
    projections(2, 4)
    projections(3, 3)
    avoidance()
    patches(2, 4)
    patches(3, 4)
    patches(2, 6)
