"""Gate-level finite checks for compose.md, using packed truth tables."""

from itertools import product


def exercise(k):
    n = 2**k
    rows = list(product(range(n), repeat=2))
    one = (1 << len(rows)) - 1

    def table(f):
        return sum(int(f(p, q)) << i for i, (p, q) in enumerate(rows))

    def bits(f):
        return [table(lambda p, q: f(p, q) >> j & 1) for j in reversed(range(k))]

    x, y = bits(lambda p, q: p), bits(lambda p, q: q)
    zero, unit = (0, one), (one, 0)
    binary = unary = wrong = 0

    def land(a, b):
        nonlocal binary
        binary += 1
        return a & b

    def lor(a, b):
        nonlocal binary
        binary += 1
        return a | b

    def neg(a):
        nonlocal unary
        unary += 1
        return one ^ a

    def maj(a, b, c):
        return lor(land(a, b), land(lor(a, b), c))

    def add(a, b, c):
        m = [maj(a[j], b[j], c[j]) for j in (0, 1)]
        s = []
        for j in (0, 1):
            u, v, w, z = [land(land(a[i], b[h]), c[i ^ h ^ j])
                          for i, h in product(range(2), repeat=2)]
            s.append(lor(lor(u, v), lor(w, z)))
        return tuple(s), tuple(m)

    def producer(raw, i, supplies):
        # Original NOT inputs equal the raw bits by induction. Erroneous
        # supplies can change later producers in either direction.
        nonlocal wrong
        if i == 0:
            return raw[i]
        if i % 2:
            u = lor(raw[i], land(raw[i-1], supplies[i-1]))
        else:
            u = land(raw[i], lor(raw[i-1], supplies[i-1]))
        wrong += (u != raw[i])
        return u

    def fold(pairs, r):
        for a, b in reversed(pairs):
            r = maj(a, b, r)
        return r

    def inner(t, z):
        diff, carry = [], unit
        for a, b in zip(t[::-1], ([zero] + z)[::-1]):
            d, carry = add(a, b[::-1], carry)
            diff.insert(0, d)
        supplies = [d[1] for d in diff[1:]]
        pairs = [(producer(y, i, supplies), b) for i, b in enumerate(supplies)]
        answer = lor(carry[1], land(diff[0][1], fold(pairs, one)))
        return answer, pairs

    def outer(t):
        before = binary
        pairs, supplies = [], []
        for i in range(k):
            a = producer(x, i, supplies)
            b, _ = inner(t, pairs + [zero] + [unit] * (k-i-1))
            pairs.append((a, b))
            supplies.append(b)
        r, final = inner(t, pairs)
        result = fold(pairs, r)
        cone = 2 * (k-1)
        assert binary - before == cone + 4*k + (k+1)*(cone + 34*k + 32)
        return result, pairs, final

    for target in range(2*n):
        t = [unit if target >> j & 1 else zero for j in reversed(range(k+1))]
        r, left, right = outer(t)
        assert r == table(lambda p, q: p + q >= target)
        ties = table(lambda p, q: p + q == target)
        for raw, pairs in ((x, left), (y, right)):
            for v, (u, b) in zip(raw, pairs):
                assert ((u ^ v) | (b ^ v ^ one)) & ties == 0
    assert unary == 0
    binary = 0
    prefix = []
    for j in reversed(range(k+1)):
        a, _, _ = outer(prefix + [unit] + [zero]*j)
        assert a == table(lambda p, q: (p+q) >> j & 1)
        prefix.append((a, neg(a)))
    answer, left, right = outer(prefix)
    assert answer == one
    for raw, pairs in ((x, left), (y, right)):
        assert pairs == [(v, one ^ v) for v in raw]
    assert unary == k + 1
    if k >= 2:
        assert wrong > 0
    print(f"k={k} triples={2*n**3} replays={n**2} gates={binary+unary} NOTs={unary}")


if __name__ == "__main__":
    for width in range(1, 6):
        exercise(width)
    for exponent in range(4, 31):
        ports, k = 2**exponent, exponent-1
        assert ports.bit_length() == k+2
        assert (2*(2**k-1)).bit_length() == k+1
        cap = ports**8
        assert 80*(cap//(160*(k+1)**2)+ports)*(k+1)**2 + 1 <= cap
        assert 80*(cap+ports)*(k+1)**2 > cap
    print("power-of-two boundary and sufficient slack checked for exponents 4 to 30")
