"""Exact finite checks of the counting, storage and parameter arguments.

Supplied finite incidence relations only. No circuit minimization is used.
Run from this folder with python3 -B profiles.py and assertions on.
"""
from itertools import combinations, product
from math import comb, isqrt


def cylinder_checks():
    # Three eligible rows, two outside bits. Each mask encodes all
    # accepting columns of its row. Test every binary relation.
    cylinders = []
    for fixed in range(4):
        for value in range(4):
            if value & ~fixed:
                continue
            mask = sum(1 << y for y in range(4) if y & fixed == value)
            cylinders.append((fixed.bit_count(), mask))
    ties = 0
    tests = 0
    for rows in product(range(16), repeat=3):
        positives = sum(row.bit_count() for row in rows)
        for r in range(1, 4):
            yes = no = 3
            for q, mask in cylinders:
                good = sum(row & mask == mask for row in rows)
                hit = sum(bool(row & mask) for row in rows)
                if good >= r:
                    assert r * 2**(2-q) <= positives
                    yes = min(yes, q)
                if hit >= 3-r+1:
                    assert sum(not row & mask for row in rows) < r
                if 3-hit >= r:
                    no = min(no, q)
            for fixed in range(4):
                q = fixed.bit_count()
                count = 2**q * (3-r+1)
                if count > positives:
                    # The averaging claim works for each specific set of pins.
                    assert any(sum(not any(row >> y & 1 for y in range(4)
                                           if y & fixed == value) for row in rows) >= r
                               for value in range(4) if not value & ~fixed)
                    assert no <= q
                if count == positives and no > q:
                    ties += 1
            # Independently permit arbitrary (noncylinder) outside cells.
            for subset in combinations(rows, r):
                for cell in range(1, 16):
                    cost = min(q for q, mask in cylinders if mask & cell == mask)
                    if all(row & cell == cell for row in subset):
                        assert yes <= cost
                    if all(not row & cell for row in subset):
                        assert no <= cost
            tests += 1
    assert ties > 0
    print("relation/list cases", tests, "strict threshold ties", ties)


def sparse_checks():
    # A linear compression of four bits into three has a nonzero
    # kernel vector. Choose it outside all pair differences.
    def project(x, v):
        i = v.bit_length()-1
        reduced = x ^ v if x >> i & 1 else x
        return (reduced & ((1 << i)-1)) | ((reduced >> (i+1)) << i)

    cases = aliases = 0
    for count in range(1, 5):
        for support in combinations(range(16), count):
            forbidden = {a ^ b for a, b in combinations(support, 2)}
            v = next(z for z in range(1, 16) if z not in forbidden)
            names = {project(x, v): i for i, x in enumerate(support)}
            assert len(names) == count
            for x in range(16):
                i = names.get(project(x, v))
                assert (i is not None and support[i] == x) == (x in support)
                aliases += i is not None and x not in support
                cases += 1
    assert aliases
    print("sparse address cases", cases, "aliases removed by final comparison", aliases)


def row_checks():
    # Test the left kernel count and exact label coverage of retained rows.
    total = 0
    for g in range(1, 5):
        for count in range(g + 1):
            mass = 0
            for rows in product(range(1 << g), repeat=count):
                combinations_seen = {0}
                chosen = []
                for row in rows:
                    if row not in combinations_seen:
                        chosen.append(row)
                        combinations_seen |= {v ^ row for v in combinations_seen}
                mass += 1 << (count-len(chosen))
                images = {tuple((row & z).bit_count() % 2 for row in chosen)
                          for z in range(1 << g)}
                assert len(images) == 1 << len(chosen)
                total += 1
            assert mass * 2**g == 2**(g*count) * (2**g + 2**count - 1)
    print("secondary row matrices", total)


def table_cost(M, g, u, R):
    assert M % R == 0
    high = M//R
    groups = (R + u - 1)//u
    indicators = (high+R+1)*(M-1).bit_length() + 3
    return indicators + groups*2**u + g*high*(groups+1)


def parameters():
    # Logarithms and rounding are exact in this sample. Count generous
    # explicit overheads. No immense gate arrays are materialized.
    for j in (12, 13, 14):
        ell = 1 << j
        n, s = 1 << (ell//2), 1 << ell
        L = s*ell
        t = n*ell//16
        b = (L*L-1).bit_length()+1
        u, R, M = ell - 6*j, ell**3, s//ell**5
        d0 = (L-1).bit_length()+2
        assert 2**(d0-1) >= 2*L
        # Consumer pins give at most 40 choices per gate before the free pins.
        pin_log = (s+1)*(n+s-1).bit_length() + 6*s + (s+n).bit_length()
        assert pin_log < 2*L
        for d in (n//2, 2*ell+j):
            assert 2*(d-d0) >= d0+d0//2+3
            assert d >= t.bit_length()
            v = L-t*d-10*s*j
            g = (v+M-1)//M
            P = 1 << (g*g-1).bit_length()
            discard = M*(isqrt(g)+3)
            sparse = table_cost(((t+R-1)//R)*R, d, u, R)
            sparse += 24*((n+t)*b + d)
            outer = table_cost(M, g, u, R)
            partial = outer + 24*(n*b + P*g + b*discard)
            free = outer + 24*(n+g*ell)
            total = sparse + max(partial, free) + 4*n
            assert total < s
            print("ell", ell, "regime", "half" if d==n//2 else "short",
                  "cost per million", 10**6*total//s)


if __name__ == "__main__":
    cylinder_checks()
    sparse_checks()
    row_checks()
    parameters()
