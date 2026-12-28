"""Arithmetic replays for mean.md. No machine search or graph generation."""

from itertools import product
from math import isqrt
from random import Random


def deadline(r):
    return 16 << r.bit_length()


def timing():
    bills = endpoints = rates = 0
    last = {}
    for r in range(1, 4097):
        j = r.bit_length() - 1
        n = 1 << j
        a = j + 5
        h = deadline(r)
        assert h == 32*n == 1 << a
        for s in {0, max(0, r-1), r, r+1, r+(a+2)//2}:
            m = 1 << (a+2+2*(r-s))
            for t in {0, 1, h-1, h, h+1, m//4, m//4+1}:
                fast, slow = (max(g*(s+1)+t, 4*t) <= m for g in (48, 128))
                assert fast-slow == int(s == r and t <= h)
                assert (s >= r or fast == slow == (4*t <= m))
                assert (s <= r or not (fast or slow))
                bills += 1
        for k, p in product((20, 51), (2, 6)):
            ell = 2*k+2*r+a+4
            x = p*ell+41
            if (k, p) in last:
                assert x-last[k, p] == p*(2+(r == n))
            last[k, p] = x
            # Exact logarithms of the powers of two in (3), after
            # removing sqrt(H/x) and multiplying exponents by 2p.
            log_window = (ell-2*k-1)+(p-1)*ell-2
            assert 2*p*(x-log_window-r)+x-p*a == 2*p*(3*k+5+41)+41
            rates += 1
        for g in (1, 2, 3):
            q = 2**(2*g+2)
            length = 2*r+2*q*q-1
            # The test is a fixed affine progression, even off the
            # range reached by the compilation guard in this replay.
            assert length-(2*(r-1)+2*q*q-1) == 2
            for L in (length, 2**(j+3)-1, 2**(j+3)):
                for group in (1, 3, 29):
                    for t in (0, group*(L+1), group*(deadline(L)//16),
                              group*(deadline(L)//16)+1):
                        u = (t+group-1)//group
                        bill = max(8*(L+1)+8*u, 16*u)
                        assert (bill <= deadline(L)) == (t <= group*(deadline(L)//16))
                        endpoints += 1
    return bills, endpoints, rates


def fit(levels):
    """Reload the tree. An impossible child invalidates the entire depth."""
    feasible = [list(row) for row in levels]
    for g in reversed(range(len(levels))):
        for i, (a, b) in enumerate(levels[g]):
            if g+1 < len(levels):
                (l, u), (v, z) = feasible[g+1][2*i:2*i+2]
                a, b = max(a, l+v), min(b, u+z)
            if a > b:
                return None
            feasible[g][i] = a, b
    totals = [feasible[0][0][0]]
    for row in feasible[1:]:
        new = []
        for i, t in enumerate(totals):
            (l, u), (v, z) = row[2*i:2*i+2]
            x = max(l, t-z)
            assert l <= x <= u and v <= t-x <= z
            new.extend((x, t-x))
        totals = new
    return totals


def exhaustive():
    # All depth-two trees of capacity four with nonempty input intervals.
    # Leaves are single bits. Compute truth by trying the 16 output strings.
    def options(c):
        return [(l, u) for l in range(c+1) for u in range(l, c+1)]

    def covers(nodes, counts):
        return all(a <= z <= b for (a, b), z in zip(nodes, counts))

    yes = no = 0
    words = list(product((0, 1), repeat=4))
    for leaves in product(options(1), repeat=4):
        eligible = [w for w in words if covers(leaves, w)]
        for middle in product(options(2), repeat=2):
            some = [w for w in eligible if covers(middle, (sum(w[:2]), sum(w[2:])))]
            for root in options(4):
                possible = [w for w in some if root[0] <= sum(w) <= root[1]]
                result = fit([[root], middle, leaves])
                if possible:
                    assert tuple(result) in possible
                    yes += 1
                else:
                    assert result is None
                    no += 1
    assert fit([[(0, 4)], [(0, 2), (2, 1)]]) is None
    return yes, no


def stress():
    rng = Random(32870)
    kept = conflicts = cuts = 0
    for r, G, trial in product(range(5, 10), range(1, 5), range(35)):
        pop = 1 << r
        truth = [rng.randrange(2) for _ in range(pop)]
        tree = [[(0, pop)]]
        totals = [0]
        for g in range(1, r+1):
            row = []
            cap = pop >> g
            q = 4 << (2*g)
            for start in range(0, pop, cap):
                z = sum(truth[start:start+cap])
                if g > G and trial % 3 == 0:
                    d = rng.randrange(q)
                elif g > G and trial % 3 == 1:
                    d = rng.randrange(1 + q//(1 << g))
                else:
                    # Greatest positive index, arbitrary replies in the gap.
                    d = rng.randint(max(0, (q*z)//pop-1),
                                    min(q-1, (q*z+pop-1)//pop))
                lo = max(0, ((d-1)*pop+q-1)//q)
                hi = min(cap, ((d+2)*pop)//q)
                row.append((lo, hi))
            candidate = fit(tree + [row])
            if candidate is None:
                assert g > G
                conflicts += 1
                break
            kept += g > G
            tree.append(row)
            totals = candidate
        cap = pop//len(totals)
        error = 0
        for i, y in enumerate(truth):
            error += int(i % cap < totals[i//cap])-y
            assert abs(error)*4*(1 << G) <= 7*pop
            cuts += 1
    return kept, conflicts, cuts


def mass():
    terms = small = sums = 0
    for ell, k in product(range(1, 320), range(1, 40)):
        weight, first = 0, None
        for r in range((ell-2*k-2)//2+1):
            a = ell-2*k-2-2*r
            H = 1 << a
            if (k+1)*H <= ell:
                assert (k+1)**H <= (1 << ell)
                small += 1
            else:
                first = H
                weight += 1 << r
                terms += 1
        if first is not None:
            assert weight**2 * first * (1 << (2*k)) <= 1 << ell
            assert ell < first*(k+1)
            sums += 1
    # A fixed spelling, one growing spelling, both using H_0.
    for k0, j in product((60, 89), range(10, 48)):
        n = 1 << j
        for k in (k0, k0 + isqrt(j)):
            for r in (n, 2*n-1):
                ell = 2*k + 2*r + j + 7
                assert 2*n <= ell <= 5*n and (k+1)*deadline(r) > ell
                assert ell == 2*k + 2*r + deadline(r).bit_length()+1
    return small, terms, sums


if __name__ == "__main__":
    print("gate, grouped endpoint, charge", *timing())
    print("feasible, infeasible", *exhaustive())
    print("later levels kept, conflicts, cuts", *stress())
    print("short, residual, sums", *mass())
