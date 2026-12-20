"""Exact checks for the signed Walsh raising operator, with integer complex pairs."""
from itertools import product


def hadamard(v):
    w = list(v)
    h = 1
    while h < len(w):
        for i in range(len(w)):
            if not i & h:
                w[i], w[i+h] = w[i]+w[i+h], w[i]-w[i+h]
        h *= 2
    return w


def parity(x):
    return (-1)**x.bit_count()


def signed(v, masks, signs):
    # Eight times the sum of signed erasures.
    return [sum(s * parity(x & m) * sum(v[(x & ~m) | (y*(m//7))]
                                        for y in range(8))
                for m, s in zip(masks, signs)) for x in range(len(v))]


def verify(v, masks, signs):
    a = hadamard(v)
    b = hadamard(signed(v, masks, signs))
    for x in range(len(b)):
        u = 8*sum(s*a[x ^ m] for m,s in zip(masks, signs) if x & m == m)
        assert b[x] == u
        # Triangle bound for real and imaginary parts separately.
        assert abs(b[x].real) <= 8*sum(abs(a[x ^ m].real) for m in masks)
        assert abs(b[x].imag) <= 8*sum(abs(a[x ^ m].imag) for m in masks)
    return len(b)


def sections():
    # Mix several unrelated affine conditions. Gaussian integers here and
    # all intermediate results lie inside the exact binary64 integer range.
    cols = [(343, 99, 450), (158, 261), (389, 112), (321, 508, 170)]
    phases = [2-1j, -2-4j, 3j, 1+1j]
    v = [sum(u for c,u in zip(cols,phases)
             if all(parity(x & t) == parity(37 & t) for t in c)) for x in range(512)]
    support = sum(z != 0 for z in hadamard(v))
    assert support <= sum(2**len(c) for c in cols)
    tested = pins = 0
    for free in product((0,1), repeat=3):
        bits = [i for i,f in enumerate(free) if f]
        mask = sum(7 << (3*i) for i in bits)
        for z in range(512):
            if z & mask:
                continue
            w = [v[z | sum(((x >> (3*k)) & 7) << (3*i)
                           for k,i in enumerate(bits))] for x in range(8**len(bits))]
            assert sum(u != 0 for u in hadamard(w)) <= support
            masks = [7 << (3*i) for i in range(len(bits))]
            for signs in product((-1,1), repeat=len(bits)):
                tested += verify(w, masks, signs)
            pins += 1
    return support, pins, tested


def spike(h,l):
    # Graphs of all binary linear maps. Each nonzero input gives the
    # same multiplicity for each output. The zero input is exceptional.
    K = 1 << (l*h)
    m = K >> l
    counts = [0]*(1 << (h+l))
    for rows in product(range(1 << h), repeat=l):
        for a in range(1 << h):
            b = sum(((a & t).bit_count() % 2) << i for i,t in enumerate(rows))
            counts[a + (b << h)] += 1
    assert counts[0] == K
    for z,c in enumerate(counts):
        if z & ((1 << h)-1):
            assert c == m
    # Squared norm is sum(count^2)/(2^h K m).
    assert sum(c*c for c in counts) == K*m*((1 << l)+(1 << h)-1)
    return h,l,K,1 << (l-h)


if __name__ == '__main__':
    print("support, pinned sections, output tests", sections())
    for h,l in ((1,8),(2,6),(3,5)):
        print("input bits, output bits, labels, spike cost", spike(h,l))
