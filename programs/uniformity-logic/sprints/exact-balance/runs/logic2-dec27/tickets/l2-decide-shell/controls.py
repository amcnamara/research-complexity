"""Finite shell counts, synthetic fields and supplied errors. No machine search."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def dyadic(x):
    return 1 << (x.bit_length() - 1)


def gate_offsets():
    calls = unequal = seams = 0
    max_load = 0
    for p, n in product((2, 6, 14), range(4, 11)):
        N = 1 << n
        b, h0 = 5, 11
        visits = {}
        offsets = set()
        for r in range(N, 2 * N):
            R = r + 1
            # Illustrative single deadline at eta = 1/4.
            a = ((R**5).bit_length() - 1) // 4
            assert (1 << (4*a)) <= R**5 < (1 << (4*(a+1)))
            for k in range(1, n + 1):
                # Supplied synthetic gate lengths. The description may vary
                # across r. The scaled relation must still isolate that r.
                left = 9 + 2*k + isqrt(a+2)
                right = left + k % 4
                if left != right:
                    unequal += 1
                    assert 2*left + 2*r + a+b+2 != 2*right + 2*r + a+b+2
                for length in (left, right):
                    ell = 2*length + 2*r + a + b + 2
                    h = p*ell + h0
                    log_width = ell - 2*length - 1
                    log_Q = log_width + (p-1)*ell - 2
                    assert log_width >= 2
                    # Compare exponents after raising the factor in (2)
                    # without its square-root denominator to the power 2p.
                    assert 2*p*(h-log_Q-r) + h == 2*p*(h0+3*length+3) + p*(a+b+2) + h0
                    u = h - 2*p*r
                    assert u >= 0 and u % p == h0 % p
                    assert (ell - a - b) % 2 == 0
                    offsets.add(u)
                    visits.setdefault(h, set()).add(r)
                    calls += 1
        assert len({dyadic(h) for h in visits}) >= 1
        seams += len({dyadic(h) for h in visits}) > 1
        for h, lengths in visits.items():
            assert len(lengths) <= len(offsets)
            max_load = max(max_load, len(lengths))
        # All shifted queries may charge one spike. Check the union on
        # actual source lengths and all the permitted integer shifts.
        spike = max(visits, key=lambda h: len(visits[h]))
        union = {r for r in range(N, 2*N) if spike - 2*p*r in offsets}
        assert visits[spike] <= union and len(union) <= len(offsets)
    assert max_load > 1 and unequal and seams
    print("gate calls", calls, "unequal pairs", unequal, "seam cases", seams,
          "maximum distinct lengths at a spike", max_load)


def data_shifts():
    terms = inherited = seams = 0
    parity = Counter()
    for n in range(6, 13):
        N = 1 << n
        for r in range(N, 2*N):
            L = 4*(r+1)
            assert dyadic(L) == (4*N if r+1 < 2*N else 8*N)
            seams += L == 8*N
        # Abstract family with a sparse set of bad lengths, including
        # both endpoints of every data shell.
        bad = {r for r in range(N//8, N)
               if r in (dyadic(r), 2*dyadic(r)-1) or r % 31 == 3}
        reached, offsets = set(), set()
        for ell in range(N, 2*N):
            for k in range(1, n+1):
                if 4 * (1 << (3*k)) >= ell:  # epsilon = 1/3
                    continue
                cap = 0
                for a in range(2*n+4):
                    H = 1 << a
                    if 4**4 * H**3 > ell**4 or (k+1)*H <= ell:
                        continue
                    u = 2*k + a + 2
                    if (ell - u) % 2:
                        continue
                    r = (ell - u) // 2
                    assert N//8 <= r < N and 4*(r+1) >= ell
                    assert H**3 <= (r+1)**4 and (1 << (3*k)) <= r+1
                    assert dyadic(r) in (N//8, N//4, N//2)
                    parity[a % 2] += 1
                    offsets.add(u)
                    cap += 1 << r
                    if r in bad:
                        reached.add(ell)
                    terms += 1
                # Square (9) to compare the total capacity using integers.
                assert cap**2 * ell * (1 << (2*k)) <= (k+1) * (1 << ell)
        assert len(reached) <= len(bad) * len(offsets)
        inherited += len(reached)
    assert inherited and len(parity) == 2
    print("data terms", terms, "even and odd", parity[0], parity[1],
          "inherited bands", inherited, "exact query seams", seams)


def clamping():
    cases = 0
    for lo, width in product(range(8), repeat=2):
        hi = lo + width
        for truth, x in product(range(lo, hi+1), range(-20, 32)):
            y = max(lo, min(hi, x))
            assert abs(y-truth) <= min(abs(x-truth), width)
            cases += 1
    print("interval projections", cases)


def kernel():
    # For delay m the majorant (p+m) 2^(-floor(m/(2p))) dominates
    # sqrt(h/ell) 2^(-m/(2p)). Its infinite sum is 16p^2 - 2p.
    pairs = 0
    for p, n in product((2, 6, 14), range(3, 10)):
        N = 1 << n
        mass, running = 0, 0
        costs = {h: 0 for h in range(N, 2*N)}
        for ell in range(1, (2*N - 1)//p + 1):
            supplied = 100 if dyadic(ell) == ell else 1
            mass += supplied
            delays = set()
            column = 0
            for h in range(max(N, p*ell), 2*N):
                m = h - p*ell
                assert m not in delays
                delays.add(m)
                exponent = m // (2*p)
                assert h <= ell*(p+m) and 2*p*exponent <= m
                weight = Fraction(p+m, 1 << exponent)
                costs[h] += supplied * weight
                column += weight
                pairs += 1
            assert column <= 16*p*p-2*p
            running += supplied * column
        assert sum(costs.values()) == running <= (16*p*p-2*p)*mass
    print("band and horizon pairs", pairs)


def family_and_blocks():
    # Literal table prices. The only choice in a row is stay or right.
    assignments = 0
    for n in (16, 17, 18, 19, 20):
        N = 1 << n
        s = n // 4
        m = 1 << s
        for idx in range(m):
            length = 10+s + 7*s + idx.bit_count()
            assert length <= 10+9*s <= 3*n
        counts = Counter(i % m for i in range(N))
        assert len(counts) == m and set(counts.values()) == {N//m}
        assert (N//m)**4 <= 16 * N**3
        assignments += sum(counts.values())
    tested = 0
    for n in range(3, 12):
        N = 1 << n
        Q = 1 << (n//2)
        for r in range(N, 2*N):
            u = r % Q
            base = r-u
            for t in range(Q):
                L = 4*base + t
                assert dyadic(L) == 4*N and Q*(L//(4*Q))+u == r
                assert 2*r + N <= L
                tested += 1
    votes = 0
    for m in range(1, 11):
        for edits in product((0, 1), repeat=m):
            if 2*sum(edits) < m:
                assert sum(1-e for e in edits) > sum(edits)
                votes += 1
    print("disjoint assignments", assignments, "recovered slots", tested,
          "strict majority patterns", votes)


def easy():
    for c in (1, 5, 23):
        sizes = {2*c*j*j for j in range(1, 129)}
        for n in range(16385):
            a, rem = divmod(n, 2*c)
            assert (n in sizes) == (not rem and a > 0 and isqrt(a)**2 == a)
    print("easy square scales", 3, "through", 16384)


if __name__ == "__main__":
    gate_offsets()
    data_shifts()
    clamping()
    kernel()
    family_and_blocks()
    easy()
