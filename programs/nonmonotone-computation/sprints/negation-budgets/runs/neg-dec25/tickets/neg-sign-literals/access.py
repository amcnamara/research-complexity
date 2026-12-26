"""Ordered-query, literal and noisy-decoding controls for access.md."""

from fractions import Fraction
from itertools import product


def sub(x, y):
    return (x & y) == x


def incidence(n, r):
    cut = n // 2
    words = range(1 << n)
    x = (1 << (cut - r)) - 1
    y = (1 << (cut + r)) - 1
    upper = [v for v in words if sub(x, v) and v.bit_count() == cut + r]
    lower = [u for u in words if sub(u, y) and u.bit_count() == cut - r]
    # Symmetry lets us fix either visible endpoint. The queries remain arbitrary.
    rho = Fraction(2 * r, cut + r)
    for w in words:
        if w.bit_count() >= cut:
            hits = sum(sub(w, v) for v in upper)
            assert Fraction(hits, len(upper)) <= rho ** r
        else:
            hits = sum(sub(u, w) for u in lower)
            assert Fraction(hits, len(lower)) <= rho ** r
        assert Fraction(sum(bool(w & (v ^ x)) for v in upper), len(upper)) <= w.bit_count() * rho
        assert Fraction(sum(bool(w & (y ^ u)) for u in lower), len(lower)) <= w.bit_count() * rho
    return len(words)


def compare():
    # Four data bits, one selector pair. Query 0 has no selected address.
    words = range(16)
    pairs = [(x, y) for x in words for y in words
             if x.bit_count() == 1 and y.bit_count() == 3 and sub(x, y)]
    queries = list(product(range(4), words))
    ordered = [(u, v) for u in queries for v in queries
               if sub(u[0], v[0]) and sub(u[1], v[1])]

    def high(w):
        return w.bit_count() >= 2

    def answers(e, roles, addr, w):
        if addr in (0, 3):
            f = addr == 3
        else:
            i = addr - 1
            x, y = e[i]
            if roles & addr:
                f = high(w) or sub(x, w)
            else:
                f = high(w) and not sub(w, y)
        return f, high(w) and f, high(w) or f

    def mark(e, roles, q):
        addr, w = q
        if addr not in (1, 2):
            return False
        x, y = e[addr - 1]
        return (high(w) and sub(w, y)) if roles & addr else (not high(w) and sub(x, w))

    sites = drops = decoding = 0
    for e in product(pairs, repeat=2):
        replies = [{q: answers(e, roles, *q) for q in queries} for roles in range(4)]
        for roles, other in product(range(4), repeat=2):
            for u, v in ordered:
                _, a, b = replies[roles][u]
                _, c, d = replies[other][v]
                sites += 1
                if (a and not c) or (b and not d):
                    drops += 1
                    assert u[0] == v[0] and u[0] in (1, 2)
                    assert roles & u[0] and not other & u[0]
                    assert mark(e, roles, u) or mark(e, other, v)
        for roles in range(4):
            for (addr, w), (f, a, b) in replies[roles].items():
                # Each of the two roles is independently flipped with probability 1/3.
                correct = 0
                for noisy in range(4):
                    vote = addr == 3 or a or (b and bool(noisy & addr))
                    if vote == f:
                        correct += 2 ** (2 - (roles ^ noisy).bit_count())
                assert correct >= 6
                decoding += 1
    return sites, drops, decoding


def profiles():
    gaps = edges = 0
    # Check both bracketing words on the forward example.
    for power in range(8, 17):
        m = 1 << power
        ell = (m // power).bit_length() - 1
        k = 1 << ell
        n = m + k + 2 * ell
        for j in range((3*n + 7) // 8, 5*n // 8 + 1):
            assert k <= j <= 3*m // 4 - 1 + ell
            assert 2*k > k + 3 and k > 1
            gaps += 1
    # Reverse example. A false edge crossing the layer for every direction.
    for n in range(8, 17, 2):
        def answer(x):
            return (x & 3) == 3 or x >> 2 == (1 << (n - 2)) - 1

        for i in range(n):
            bit = 1 << i
            assert any(
                x.bit_count() == n//2 - 1 and not x & bit
                and not answer(x) and not answer(x | bit)
                for x in range(1 << n)
            )
            edges += 1
    return gaps, edges


if __name__ == "__main__":
    print("Conditional query and mask tests:", sum(
        incidence(n, r) for n in range(4, 11, 2) for r in range(1, n // 2)
    ))
    print("Ordered sites, drops, noisy responses:", compare())
    print("Bracketing comparisons, falling directions:", profiles())
