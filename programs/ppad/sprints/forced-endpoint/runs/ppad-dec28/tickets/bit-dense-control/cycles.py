"""Check the lifted edge sets from individual local tables on small cubes."""
from itertools import product

BITS = (0, 1)
ZERO = (0, 0, 0)
CHECKS = ((0, 1), (1, 2))


def row(names, f):
    assert len(names) == len(set(names)) <= 3
    return tuple(names), tuple(int(f(*v)) for v in product(BITS, repeat=len(names)))


def at(r, u):
    names, values = r
    address = 0
    for pos in names:
        address = 2 * address + u[pos]
    return values[address]


def raw(s, p):
    m = len(s)
    width = m.bit_length()
    bits = ['1'*m, '0']
    for names, values in s+p:
        bits.append(f'{len(names):02b}')
        bits.extend(f'{pos+1:0{width}b}' for pos in names)
        bits.append('0' * (width * (3-len(names))))
        bits.append(''.join(map(str, values)).ljust(8, '0'))
    text = ''.join(bits)
    assert len(text) == m+1 + 2*m*(10+3*width)
    return text


def build(b, x, sigma, pi, broken=None):
    # Base, one pair test, three data bits, two flags, two copies, stop bit.
    t, v, stray = (b, 1-b, 1), (1-b, b, 0), (0, 0, 1)
    s, p = [], []
    for j in range(3):
        s.append(row(range(3), lambda *u: (v if u == t else stray if u == stray else t)[j]))
        p.append(row(range(3), lambda *u: (t if u == v else stray if u == stray else ZERO)[j]))
    anchor = t.index(1)
    s.append(row([2, anchor, 3], lambda a, b, h: (a ^ b) & (1-h) if broken != 'pair' else 0))
    p.append(row([3], lambda h: h))
    const = row(range(3), lambda *_: 0)
    for bit in x:
        s.append(row([anchor, v.index(1), 3], lambda a, d, h: bit*a*(1-d)*(1-h)))
        p.append(const)
    for i, (a, d) in enumerate(CHECKS):
        s.append(const)
        p.append(row([9+pi[i], 4+a, 4+d], lambda y, u, w: y | (u & w)))
    for j in range(2):
        s.append(row([7+sigma[j], 0, 1], lambda c, *_: c))
        p.append(const)
    s.append(row([7, 11], lambda c, h: c & (1-h) if broken != 'stop' else 0))
    p.append(row([11], lambda h: h))
    assert len(s) == len(p) == 12
    return s, p, t, v


def evaluate(b, x, sigma, pi, broken=None):
    s, p, t, v = build(b, x, sigma, pi, broken)
    m = len(s)
    zero = (0,) * m
    assert tuple(at(r, zero) for r in p) == zero
    edges = set()
    for u in product(BITS, repeat=m):
        w = tuple(at(r, u) for r in s)
        if all(at(r, w) == ui for r, ui in zip(p, u)):
            edges.add((u, w))
    mid = t + (0,) * (m-3)
    end = v + (0,) + x + (0,)*5
    expected = {(zero, mid)}
    independent = not any(x[i] and x[j] for i, j in CHECKS)
    if independent:
        expected.add((mid, end))
    if broken:
        assert expected < edges
        return len(edges - expected)
    assert edges == expected
    src, dst = ({e[i] for e in edges} for i in BITS)
    assert (src ^ dst) - {zero} == {end if independent else mid}
    assert (end if independent else mid)[0] == b ^ independent
    return raw(s, p)


if __name__ == '__main__':
    same, swap = (0, 1), (1, 0)
    words = set()
    for b, (sigma, pi) in product(BITS, [(same, swap), (swap, same)]):
        cube = {x: evaluate(b, x, sigma, pi) for x in product(BITS, repeat=3)}
        for x, word in cube.items():
            assert word not in words
            words.add(word)
            changed = {j for j, (a, d) in enumerate(zip(cube[ZERO], word)) if a != d}
            assert changed == {13+(4+i)*22+14+4 for i in range(3) if x[i]}
    print(f'{len(words)} prints, {len(words)*4096} vertex tests')
    for defect in ['pair', 'stop', 'cycle']:
        print(defect, 'extra edges:', evaluate(0, ZERO, same,
                                              same if defect == 'cycle' else swap, defect))
