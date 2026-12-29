"""Check the charged change of original terms for four independent flags."""
from itertools import product

BITS = (0, 1)


def run():
    wrong = total = identities = 0
    for bits in product(BITS, repeat=15):
        total += 1
        v, p, b, z = bits[:4], bits[4:11], bits[11:14], bits[14]
        # p[0..3] copies v, p[4..5] are ORs and p[6] is the root.
        # b are the two child address bits then the root high bit.
        # z is the independent root low bit, with one mux definition.
        e = [a - t for a, t in zip(p[:4], v, strict=True)]
        for j in range(2):
            i = 2*j + b[j]
            err = p[4+j] - p[i]
            if err:
                assert (p[4+j] != p[2*j] | p[2*j+1] or
                        b[j] != 1-p[2*j])
            e.append(err + e[i])
            assert e[-1] == p[4+j] - v[i]
        child = b[2]
        err = p[6] - p[4+child]
        if err:
            assert p[6] != p[4] | p[5] or child != 1-p[4]
        shift = 0
        for d in BITS:
            diff = int(d == b[child]) - int(d == z)
            if diff:
                assert z != b[child]
            shift += diff*v[2*child+d]
        q = v[2*child+z]
        residue = err + e[4+child] + shift
        assert residue == p[6] - q
        wrong += int(bool(residue))

        guards = []
        for i in range(4):
            prefix = 1
            first = 0
            path = [i, 4+i//2, 6]
            for j, gate in enumerate(path):
                term = v[i]*(1-p[6])*prefix*(1-p[gate])
                if term:
                    if not j:
                        assert p[i] != v[i]
                    else:
                        assert p[path[j-1]] == 1 and p[gate] == 0
                first += term
                prefix *= p[gate]
            assert first == v[i]*(1-p[6])
            guards.append(first)
        # In this slice the old proof can simply add the four source units.
        if sum(v) == 1:
            identities += 1
            assert q + residue + sum(guards) == 1
    print('address assignments', total, 'nonzero root residual', wrong,
          'full identities on one-hot slice', identities)


def hybrid():
    # One selected branch. Every changed index test has a single wrong gate.
    for width in range(1, 5):
        strings = list(product(BITS, repeat=width))
        for a, z, j in product(strings, repeat=3):
            total = 0
            for i in range(width):
                term = (a[:i] == j[:i]) * (z[i+1:] == j[i+1:]) * (
                    int(a[i] == j[i]) - int(z[i] == j[i]))
                assert not term or a[i] != z[i]
                total += term
            assert total == int(a == j) - int(z == j)
    print('index test telescopes through width four')


if __name__ == '__main__':
    run()
    hybrid()
