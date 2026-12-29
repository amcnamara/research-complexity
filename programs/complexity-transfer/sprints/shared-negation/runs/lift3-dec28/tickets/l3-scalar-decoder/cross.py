"""Local mixed gate proof, transcript descent and adversarial two-bit choices."""

from itertools import product

BITS = (0, 1)


def local():
    inputs = []
    for x in product(BITS, repeat=5):
        p, q, e, f, n = x
        if ((n == e == p and f == q) or (n == q and e == f <= q)
                or (p == q <= n)):
            inputs.append(x)
    total = 0
    for x, y, gate in product(inputs, inputs, (min, max)):
        p, q, e, f, n = map(gate, x, y)
        if p == q == 1 and e == f:
            assert n
        total += 1
    print('binary gate profiles', total)


def protocols(a, b, mode):
    a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
    live = (a0 | a1) & (b0 | b1)
    # Only mixed gates are recorded. All locations have fixed wiring.
    if mode != 'cross':
        mask = (1 - (b0 | b1)) if mode == 'masked' else 0
        u, v = a0 | (b1 | mask), a1 | (b0 | mask)
        return (mask, (u, v, live, u & v, u & v & live))
    u, v = a0 & b1, a1 & b0
    d = (a0 & a1) | (b0 & b1)
    c = u | v
    z = (1 - c) | d
    return c, (u, v, c, 1-c, d, live, z, live & z)


def controls():
    for mode in ('clauses', 'masked', 'cross'):
        values = {(a, b): protocols(a, b, mode) for a, b in product(range(4), repeat=2)}
        assert all(v[-1] == bool(a & b) for (a, b), (_, v) in values.items())
        assert values[1, 1] == values[2, 2]
        assert (values[1, 0][1] == values[2, 0][1]) == (mode != 'clauses')
        assert (values[1, 2][0] > values[1, 1][0]) == (mode == 'cross')
        assert (values[1, 0][0] > values[1, 1][0]) == (mode == 'masked')
    print('full local decisions', 48)


def intervals():
    paths = 0
    for m in range(1, 6):
        for w in product(range(5), repeat=m+1):
            if any(a < b for a, b in zip(w, w[1:])):
                continue
            options = [range(b+1, a+1) if a > b else (None,)
                       for a, b in zip(w, w[1:])]
            for neg in product(*options):
                signed = {2*x+1 for x in w}
                cuts = set()
                for p, n in zip(w[1:], neg):
                    if n is None:
                        continue
                    signed.add(2*n)
                    span = set(range(p+1, n+1))
                    assert not span & cuts
                    cuts.update(span)
                word = [x % 2 for x in sorted(signed)]
                assert sum(a > b for a, b in zip(word, word[1:])) == m-neg.count(None)
                paths += 1
    for k in range(40):
        for q in range(k+1):
            assert (q+1)*2**(k-q) <= 2**k
    print('nested transcript paths', paths)


if __name__ == '__main__':
    local()
    controls()
    intervals()
