"""Small exact decision matrix and integer checks for late.md."""
from itertools import product

from cross import tables


def small():
    # Address (z, y, X[4], D[2]). Core G=z at cost zero. Its last
    # y=0 output is 1. Cut before that payload bit and the 64 choices.
    yes = tables(8, 3)
    guards = (0, 3, 12, 15)
    total = flipped = 0
    for a in (3, 12):
        prefix = sum(1 << i for i in range(128, 191) if (i >> 2) & a == a)
        results = []
        for v, t in product((0, 1), guards):
            column = sum(1 << i for i in range(192, 256) if (i >> 2) & t == t)
            word = prefix | (v << 191) | column
            label = word in yes
            assert label == (v == 1 and t & a == t)
            results.append(int(label))
            if label:
                assert (word ^ (1 << 255)) not in yes
                flipped += 1
            total += 1
        print("Chosen bundle", a, "labels", results)
    print("YES catalogue, cells, rejected final flips:", len(yes), total, flipped)


def lookup_price(bits, ell):
    """Last bits of a power-of-two table with the rest set to zero."""
    w = 1 << (ell * ell - 1).bit_length()
    p = ell - 4*(ell-1).bit_length()
    groups = (w+p-1)//p
    active = (bits+w-1)//w
    inputs = (bits-1).bit_length()
    rows = (1 << inputs)//w
    assert 0 < active <= rows
    return (2*(rows+w) + inputs + 1 + (groups << p)
            + active*(groups+1))


def packed(ell, mu_den, k):
    # S=2^ell, mu=1/mu_den, epsilon=1/4.
    n, s = ell*mu_den, 1 << ell
    m = 3*s*ell//4
    a = (m-1).bit_length()
    r = 1 << (4*k+5)
    z = n-a-4*k-5
    logq = ((s*ell//32).bit_length()-1)//2
    q = 1 << logq
    assert logq <= a and r*(1 << (z+a)) == 1 << n
    # A field multiplication + addition per Horner stage. The remaining
    # operations include all marker tests and the two output selections.
    degree = (n+logq-1)//logq - 1
    extra = 14*logq**2 * degree + 32*n
    price = lookup_price(m, ell) + lookup_price(q*q, ell) + extra
    assert price <= s-2*k-1
    assert (1 << (z-2+a)) > (n+s+2).bit_length() + s*(3*(n+s+2)**2).bit_length()
    data = 1 << (z-1+a)
    suffix = m+(r//2 << a)
    assert data % q == 0 and data > 1024*n*suffix
    degree_cap = 4*mu_den
    group = q // (4*degree_cap)
    entropy = group*q//2
    assert degree <= degree_cap and group*q - degree_cap*group*(group-1)//2 >= entropy
    return 1000*price//s, suffix.bit_length()-1, entropy.bit_length()-1


def saturation():
    # Verify all intermediate substitutions stay off the protected part.
    # At r1 OR F build one new point term, then set r2 to one.
    count = 0
    for target in range(256):
        def start(e, x, a, b):
            return a if e else x % 2
        table = {(e, x, a, b): start(e, x, a, b)
                 for e, x, a, b in product(range(2), range(8), range(2), range(2))}

        def step(fn):
            new = {(e, x, a, b): table[e, x, *fn(x, a, b)] for e, x, a, b in table}
            assert all(new[k] == v for k, v in table.items() if not k[0])
            return new

        for point in range(8):
            if not (target >> point) & 1:
                continue
            table = step(lambda x, a, b: (a | b, b))
            for i in range(3):
                if point >> i & 1:
                    table = step(lambda x, a, b: (a, b & (x >> i & 1)))
                else:
                    table = step(lambda x, a, b: (a, 1-b))
                    table = step(lambda x, a, b: (a, b | (x >> i & 1)))
                    table = step(lambda x, a, b: (a, 1-b))
            table = step(lambda x, a, b: (a, 1))
        assert all(table[1, x, a, b] == (a | (target >> x & 1))
                   for x, a, b in product(range(8), range(2), range(2)))
        count += 1
    print("All point-substitution targets:", count)


if __name__ == "__main__":
    small()
    saturation()
    for ell, mu_den in product((256, 512, 1024), (9, 16)):
        for k in (1, ell//16):
            print("L, denominator, pairs:", ell, mu_den, k,
                  "permille, log tail, log entropy:", packed(ell, mu_den, k))
