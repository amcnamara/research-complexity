"""Finite controls for the SOURCE argument. Run with Python 3.12+.

The list machine is a counterexample built from literal words. It makes
no queries about circuit size. The tiny row examples test the law alone.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def rows(n, modulus, coeff):
    """Two coefficients, low P lanes of each evaluation, in binary order."""
    P = 1 << (n.bit_length() - 1)
    word = []
    for j in range((1 << n) // P):
        x, y, value = j, coeff[1], coeff[0]
        while y:
            if y & 1:
                value ^= x
            y >>= 1
            x <<= 1
            if x >> n:
                x ^= modulus
        word.extend((value >> i) & 1 for i in range(P))
    return tuple(word)


def laws():
    for n, modulus, expected in [(3, 0b1011, 2), (4, 0b10011, 1)]:
        fibers = Counter(rows(n, modulus, a) for a in product(range(1 << n), repeat=2))
        assert set(fibers.values()) == {expected}
        print("row example", n, "distinct", len(fibers), "each fiber", expected)
        # External choice among singleton scanners. Each donor admits a
        # fast choice, although the mass for each individual choice is small.
        for x in fibers:
            assert Fraction(fibers[x], fibers.total()) == Fraction(1, len(fibers))
            assert sum(x == y for y in fibers) == 1
        assert len(fibers) >= 1 << n
    skew = Counter({0: 7, 1: 1})
    assert Fraction(skew[1], skew.total()) == Fraction(1, 8) < Fraction(1, len(skew))


def list_paths(n, words):
    """Enumerate all paths, leaving the next input bit free until consumed.

    States are tuples. Each instruction has the form (next state, new
    work bit, direction, consumed symbol or None). All stationary-input
    instructions ignore the input. Only the relation from a full row
    label to a low address label uses the list, with no clock or position.
    """
    N, a, d = 1 << n, n - 6, n - 3
    assert n >= 8 and len(words) == 1 << a and all(len(w) == N for w in words)
    # For each row label precompute the allowed local transitions.
    edge = []
    for row in range(1 << d):
        w, hi = divmod(row, 8)
        edge.append(tuple((("verify", d, lo), words[w][(hi << d) + lo])
                          for lo in range(1 << d)))

    def moves(q, bit):
        tag = q[0]
        if tag == "choose":
            j = q[1]
            after = ("choose", j + 1) if j + 1 < a else ("rewind", a)
            for value in (0, 1):
                yield after, value, 1, None
        elif tag == "rewind":
            j = q[1]
            after = ("rewind", j - 1) if j > 1 else ("read", 0, 0)
            yield after, bit, -1, None
        elif tag == "read":
            _, size, value = q
            if size < d:
                yield ("read", size + 1, 2 * value + bit), bit, 1, None
            else:
                for after, symbol in edge[value]:
                    yield after, bit, 0, symbol
        elif tag == "verify":
            _, size, value = q
            high, rest = divmod(value, 1 << (size - 1))
            if high == bit:
                after = ("verify", size - 1, rest) if size > 1 else ("turn",)
                yield after, bit, 1, None
        elif tag == "turn":
            yield ("back", 2 * d - 1, 1), bit, -1, None
        else:
            assert tag == "back"
            _, j, carry = q
            carry, new = divmod(bit + carry, 2) if j >= a else (carry, bit)
            if j:
                yield ("back", j - 1, carry), new, -1, None
            else:
                yield (("final",) if carry else ("read", 0, 0)), new, 0, None

    todo = [(("choose", 0), 0, 0, (), 0)]
    reached, out = set(), Counter()
    cost = 2 * a + (4 * d + 2) * N
    while todo:
        q, h, tape, prefix, t = todo.pop()
        assert 0 <= h <= 2 * d and t <= cost
        reached.add(q)
        if q == ("final",):
            assert t == cost and len(prefix) == N
            out[prefix] += 1
            continue
        old = (tape >> h) & 1
        for after, new, move, symbol in moves(q, old):
            next_prefix = prefix if symbol is None else prefix + (symbol,)
            assert len(next_prefix) <= N
            todo.append((after, h + move, tape ^ ((old ^ new) << h), next_prefix, t + 1))
    states = (1 << (d + 2)) + 2 * a + 4 * d - 1
    assert len(reached) <= states <= N
    assert out == Counter(words)
    print("list example", n, "states reached", len(reached), "allocated", states,
          "accepting paths", out.total(), "distinct", len(out), "steps", cost)


def budgets():
    tests = 0
    for n in range(8, 257):
        N, P = 1 << n, 1 << (n.bit_length() - 1)
        lo, hi = (1 << 21) * n**3, N // (64 * n)
        a, d = n - 6, n - 3
        assert (1 << (d + 2)) + 2 * a + 4 * d - 1 <= N
        assert 2 * a + (4 * d + 2) * N <= 4 * n * N
        for S in {lo, hi, n**7, 1 << 44, 1 << (n // 2)}:
            if not lo <= S <= hi:
                continue
            r = S // (64 * n * n)
            b = (r.bit_length() - 1) * r * P // 32
            L0 = N * S * (S.bit_length() - 1) // ((1 << 28) * n**2)
            Lmax = N * b // (4096 * n)
            assert N <= L0 <= Lmax
            for L in {N, L0, Lmax, (N + L0) // 2}:
                D = N * b // (4096 * L)
                assert n <= D and 4096 * D <= b and 4096 * D * L <= N * b
                U, V = (L + N) // b, N // (16 * b)
                B = 18*n + 128*D + 2*(33*n + 128*D)*(U + V) + 2*(3*n + b)*V
                assert 2 * B < N
                # The first power of two k with D*k >= N^2.
                bits = ((N * N - 1) // D).bit_length()
                k = 1 << bits
                assert k <= N * N <= k * D and k * D < 2 * N * N
                for exponent in (n, 32 * D):
                    log_failure = n + N + 72 * N**2 + k * (exponent + bits - 128 * D)
                    assert log_failure <= -20 * N * N
                tests += 1
            if n == 64 and S == 1 << 44:
                assert L0 == 704 * N and 4 * n * N <= L0
    print("deadline and sampling parameter tests", tests)


if __name__ == "__main__":
    laws()
    zeros, ones = (0,) * 256, (1,) * 256
    even = (0, 1) * 128
    single = zeros[:-1] + (1,)
    list_paths(8, [zeros, ones, even, single])
    list_paths(8, [even, zeros, even, zeros])
    budgets()
