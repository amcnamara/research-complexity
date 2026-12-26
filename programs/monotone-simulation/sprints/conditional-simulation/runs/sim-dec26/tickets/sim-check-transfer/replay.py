"""Independent finite controls for the two ranks and the local layer cost."""

from functools import reduce
from math import comb, isqrt


def inversion(n):
    """Pack every n-bit input into one truth table per wire, including constants."""
    ones = (1 << (1 << n)) - 1
    bits = [sum(((x >> i) & 1) << x for x in range(1 << n)) for i in range(n)]
    gates = negations = 0

    def meet(a, b):
        nonlocal gates
        gates += 1
        return a & b

    def join(a, b):
        nonlocal gates
        gates += 1
        return a | b

    def negate(a):
        nonlocal gates, negations
        gates += 1
        negations += 1
        return ones ^ a

    def thresholds(inputs):
        row = [ones] + [0] * n
        for i, x in enumerate(inputs, 1):
            for k in range(i, 0, -1):
                row[k] = join(row[k], meet(x, row[k - 1]))
        return row

    def masks(cuts):
        if len(cuts) == 1:
            return [ones]
        parents = masks(cuts[::2])
        right = [meet(p, start) for p, start in zip(parents, cuts[1::2])]
        even = negate(reduce(join, right))
        result = []
        for i, child in enumerate(right):
            result.extend((meet(parents[i], even), child))
        return result + parents[len(right):]

    flags = masks(thresholds(bits))
    assert len(flags) == n + 1
    for i, x in enumerate(bits):
        other = thresholds(bits[:i] + [0] + bits[i + 1:])
        out = reduce(join, (meet(a, b) for a, b in zip(flags, other, strict=True)))
        assert out == ones ^ x
    assert negations == n.bit_length()
    assert gates == n * (n + 1) + 3 * n + n * (n * (n + 1) + 2 * n + 1)
    return 1 << n


def graph_candidates():
    """Test extremal tails after the first mismatch. Each keep test is positive."""
    cases = 0
    for q in range(9):
        for actual in range(1 << q):
            definite, possible = [], []
            for label in range(1 << q):
                lower_bits = (1 << max(0, (actual ^ label).bit_length() - 1)) - 1
                least = actual & ~lower_bits
                most = actual | lower_bits
                if least & label == label:
                    definite.append(label)
                if most & label == label:
                    possible.append(label)
                cases += 1
            assert max(definite) == max(possible) == actual
    return cases


def tied_pairs():
    """A singleton support on the chosen diagonal checks all off-rank data."""
    pairs = 0
    for k in range(1, 14):
        for q in range(6):
            size = 1 << q
            for i in range(k):
                for j in range(size):
                    layers = [set() for _ in range(k + size - 1)]
                    for a in range(i + 1):
                        for b in range(j + 1):
                            layers[a + b].add((a, b))
                    assert [bool(s) for s in layers] == [l <= i + j for l in range(len(layers))]
                    assert layers[i + j] == {(i, j)}
                    pairs += 1
    return pairs


def monotone(m):
    if not m:
        return [0, 1]
    prev = monotone(m - 1)
    return [lo | (hi << (1 << (m - 1))) for lo in prev for hi in prev if lo & hi == lo]


def rails():
    """Check both substitution directions on every increasing bit through four inputs."""
    cases = 0
    for m in range(1, 5):
        fs = monotone(m)
        assert len(fs) == (3, 6, 20, 168)[m - 1]
        for f in fs:
            for x in range(1 << m):
                y = f >> x & 1
                u = x.bit_count()
                for i in range(m):
                    bit = (x >> i) & 1
                    t = u - bit
                    lo, hi = (f >> (x & ~(1 << i))) & 1, (f >> (x | (1 << i))) & 1
                    for a in range(u + 1):
                        for e in range(u, m + 1):
                            # Pinned rule uses the clipped zero restriction.
                            pinned = (a <= t and lo) or t >= e
                            for outside in (0, 1):
                                child = hi if a <= t < e else outside
                                dual = a <= t and (t >= e or child)
                                for z in (pinned, dual):
                                    if y and not bit:
                                        assert z
                                    if not y and bit:
                                        assert not z
                            cases += 1
    return cases


def bands(m, d):
    return (m + d - 1) // d


def lengths():
    # Check the actual inverse length and both ends of every square step.
    for v in range(2, 4097):
        n, edges = 8 * v**2, comb(v, 2)
        assert n <= 32 * edges
        for a in (n, 8 * (v + 1)**2 - 1):
            assert isqrt(a // 8) == v and 16 * edges <= a <= 72 * edges
    # Stress independent arithmetic variables, without assuming that every
    # such combination is produced by the prime and logarithm schedules.
    cases = 0
    for m in range(1, 41):
        for d in range(1, m + 3):
            k = bands(m, d)
            for w in range(m + 1):
                active = [i for i in range(k) if i * d + 1 <= w <= (i + 1) * d]
                assert active == ([(w - 1) // d] if w else [])
            for j in range(1, 10):
                copies = 2 * ((1 << j) - 1)
                for q in range(9):
                    cuts = copies * (k - 1) + (1 << q) - 1
                    claimed = (1 << q) + bands(copies * m, d) - 1
                    assert cuts + 1 <= claimed
                    assert cuts.bit_length() <= (claimed - 1).bit_length()
                    cases += 1
    return cases


def boundaries():
    # Exact least primes for integer log log n. Allow both sides of each
    # synthetic floor boundary as well as the actual resulting j and D.
    samples = []
    for l in range(5, 11):
        n = 1 << (1 << l)
        m = (1 << (2 * l)) * l**3
        while any(m % p == 0 for p in range(2, isqrt(m) + 1)):
            m += 1
        Q = comb(isqrt(n // 8), 2)
        j = (Q // m).bit_length() - 1
        d = 0
        while m ** (d + 1) <= n:
            d += 1
        assert m**d <= n < m ** (d + 1)
        assert m * 2**j <= Q < m * 2**(j+1)
        for offset in (-1, 0, 1):
            assert ((m * 2**j + offset) // m).bit_length() - 1 == j - (offset < 0)
            length = m**d + offset
            exp = d - (offset < 0)
            assert m**exp <= length < m ** (exp + 1)
        J = 2 * (2**j - 1)
        assert J * m + Q <= 3 * Q <= n
        assert J * bands(m, d) <= J * m
        assert J * (bands(m, d) - 1) < bands(J * m, d)
        samples.append((l, m, j, d))
    return samples


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    print("joint input words", sum(inversion(n) for n in range(15)))
    print("actual/candidate pairs", graph_candidates())
    print("rank pairs", tied_pairs())
    print("local substitution cases", rails())
    print("rounding cases", lengths())
    print("(log log n, m, j, D)", boundaries())
