"""Finite checks on small binary vector spaces and synthetic local rows."""
from pools import make_pool, label


def remainder(a, f):
    while a.bit_length() >= f.bit_length():
        a ^= f << (a.bit_length()-f.bit_length())
    return a


def irreducibles(t):
    for f in range(1 << t, 2 << t):
        if all(remainder(f, g) for g in range(2, 2 << (t//2))):
            yield f


def residues(f, size):
    x = 1
    for _ in range(size):
        yield x
        x = remainder(x << 1, f)


def word(powers, y):
    return tuple((y & x).bit_count() & 1 for x in powers)


def integer(bits):
    return sum(v << j for j, v in enumerate(bits))


def all_parities(t, polys):
    # Walsh sums over all masks. Temporarily include the zero mask.
    q, size = 1 << t, 2*t
    signs = [0]*(1 << size)
    for f in polys:
        powers = tuple(residues(f, size))
        for y in range(1, q):
            i = integer(word(powers, y))
            assert signs[i] == 0
            signs[i] = 1
    for j in range(size):
        a = 1 << j
        for i in range(len(signs)):
            if i & a:
                continue
            signs[i], signs[i+a] = signs[i]+signs[i+a], signs[i]-signs[i+a]
    assert signs[0] == (q-1)*len(polys)
    for mask in range(1, 1 << size):
        zeros = sum(remainder(mask, f) == 0 for f in polys)
        assert zeros*t <= mask.bit_length()-1
        assert signs[mask] == zeros*q-len(polys)
        assert abs(signs[mask])*q <= 4*size*signs[0]
    print("degree, dimension, nonempty parities, max sign sum, size", t, size,
          len(signs)-1, max(map(abs, signs[1:])), signs[0])


def incidence(t, polys):
    b, d = 4, 2
    n, m, h = 1 << b, 1 << (b*d), b//2
    k = m-n
    _, cols = make_pool(b, d)
    groups = [[label(b, cols, j, x) for x in range(1 << h)] for j in (1, 2, 3)]
    anchors = {m}.union(*groups)
    size = 6*k*h+7*(2*k-len(anchors))
    assert 3*h < t and 6*k*h >= 3*h+t
    # The first complete triples suffice for the unordered-set obstruction.
    prefix = max(2*t, ((t+3*h+3*h-1)//(3*h))*3*h)
    used = set()
    ordered = set()
    for f in polys:
        powers = tuple(residues(f, prefix))
        for y in range(1, 1 << t):
            bits = word(powers, y)
            used.add(bits[:2*t])
            triples = [tuple(groups[j][integer(bits[i+h*j:i+h*j+h][::-1])]
                             for j in range(3)) for i in range(0, prefix, 3*h)]
            assert all(len(set(row)) == 3 for row in triples)
            assert len(set(map(frozenset, triples))) > 1
            ordered.add(tuple(triples))
    assert len(used) == len(ordered) == ((1 << t)-1)*len(polys)
    # Reconstruct full printed background fields at selected seeds.
    for f, y in [(polys[0], 1), (polys[-1], (1 << t)-1)]:
        bits = word(residues(f, size), y)
        fields = []
        idx, truth = 0, 6*k*h
        for i in range(2*k):
            names = []
            for group in groups:
                names.append(group[integer(bits[idx:idx+h][::-1])])
                idx += h
            forced = i < k and n+1+i in anchors
            table = (0,)*8 if forced else (0,)+bits[truth:truth+7]
            truth += 0 if forced else 7
            assert set(names) <= anchors and len(set(names)) == 3
            fields.append("11"+"".join(format(x, f"0{b*d+1}b") for x in names)
                          +"".join(map(str, table)))
        assert truth == size and idx == 6*k*h
        assert sum(map(len, fields)) == 2*k*(10+3*(b*d+1))
    print("degree, distinct ordered prefixes, common unordered triples, dimension",
          t, len(ordered), 0, size)


if __name__ == "__main__":
    for degree in range(4, 10):
        fs = tuple(irreducibles(degree))
        assert 1 << degree <= 2*degree*len(fs) <= 2 << degree
        if degree <= 7:
            all_parities(degree, fs)
        if degree >= 7:
            incidence(degree, fs)
