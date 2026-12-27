"""Exact replay of the balanced label tree and its nonnegative decomposition."""

from collections import Counter
from fractions import Fraction as F
from random import Random


def parity(x):
    return x.bit_count() & 1


def apply(columns, z):
    out = 0
    for j, v in enumerate(columns):
        if z >> j & 1:
            out ^= v
    return out


def invertible(q, rng):
    # Select images of a basis outside the span selected so far.
    span, cols = {0}, []
    while len(span) < q:
        z = rng.randrange(1, q)
        if z not in span:
            cols.append(z)
            span |= {x ^ z for x in span}
    assert len({apply(cols, i) for i in range(q)}) == q
    return cols


def dual(cols, mask, start=0):
    return sum(parity(mask & v) << (start + j) for j, v in enumerate(cols))


def oriented():
    for a in range(4):
        for b in range(4):
            cost = (a ^ b).bit_count() - (parity(a) ^ parity(b))
            assert cost == 2*sum(int(a == i)*int(b == 3-i) for i in range(4))


def replay(n, q, rate, alpha, seed):
    rng = Random(seed)
    size = 1 << (n-1).bit_length()
    assert q > 1 and q & (q-1) == 0 and 0 < alpha < 1
    m = size*rate
    den = q*m
    # Keys give the two parity masks before the local XOR. One key
    # represents four rectangle orientations, with coefficients scaled by den.
    terms = Counter()
    universe = (1 << n) - 1
    paid = 0

    def tree(start, b):
        nonlocal paid
        if b == 1:
            return [(1,)]*rate
        h = b//2
        left, right = tree(start, h)*2, tree(start+h, h)*2
        rng.shuffle(right)
        labels = []
        for u, v in zip(left, right, strict=True):
            t = invertible(q, rng)
            v = tuple(apply(t, x) for x in v)
            labels.append(u+v)
            for mask in range(1, q):
                i = dual(u, mask, start) & universe
                j = dual(v, mask, start+h) & universe
                assert i & j == 0
                paid += 4
                if i and j:
                    terms[i, j] += 4*(size//b)
        assert len(labels) == rate*b
        for z in range(1, 1 << b):
            lost = sum(apply(c, z) == 0 for c in labels)
            assert lost <= alpha*len(labels), (start, b, z, lost)
            if z.bit_count() == 1:
                assert lost == 0
        return labels

    root = tree(0, size)
    assert paid == 4*(q-1)*m*(size.bit_length()-1)
    # Direct expansion of root equality as a sum of Walsh outer products.
    weights = Counter(dual(c, mask) & universe for c in root for mask in range(q))
    rank = len(weights)
    assert rank <= min(1 << n, 1 + m*(q-1))
    unit, errors = [], []
    for z in range(1 << n):
        value = sum(w*parity(i & z)*parity(j & z) for (i, j), w in terms.items())
        lost = sum(apply(c, z) == 0 for c in root)
        error = q*lost
        assert sum(w*(1-2*parity(i & z)) for i, w in weights.items()) == error
        assert value == den*(z.bit_count()-1) + error
        unit.append(value)
        errors.append(error)
    for denom in (1, 2, 1 << (n*n)):
        # Scale by den*denom, with epsilon=1/denom.
        for x in range(1 << n):
            for y in range(1 << n):
                z = x ^ y
                h = z.bit_count()
                actual = unit[z] + (denom-1)*den*h
                assert actual >= 0
                if z == 0:
                    assert actual == 0
                else:
                    diff = actual - den*(denom*h-1)
                    assert diff == errors[z] and 0 <= diff <= alpha*den
                    if h == 1:
                        assert diff == 0
    print(f"N={n}, q={q}, rate={rate}, pairs={4**n}, unit budget={paid}, "
          f"merged={4*len(terms)}, error rank={rank}, max relative error={F(max(errors[1:]), den)}")


if __name__ == "__main__":
    oriented()
    # First case uses the proof constants. Later cases verify shorter
    # finite lists directly, including a padded input length.
    replay(4, 512, 64, F(1, 16), 1601)
    replay(7, 32, 8, F(1, 4), 701)
    replay(8, 16, 8, F(1, 4), 801)
    replay(8, 4, 16, F(1, 2), 802)
