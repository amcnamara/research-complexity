"""Check the disjoint-pair construction and its deliberate failure after tying."""

from itertools import product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cr-common-wire'))
from compiler import Positive, supports
from choice import profile


def test(tied):
    # Six-input control at the end of cr-common-wire/transfer.md.
    n = 6
    u0 = (2 if tied else 3)*n
    src = Positive(u0+4)

    def wire(i):
        return i+2

    p = src.fold('&', [src.add('|', wire(u0+i), wire(u0+2+i)) for i in range(2)])
    q = src.add('&', wire(u0), wire(u0+1))
    m = src.fold('&', [wire(n+i) for i in range(n)])
    selector = src.add('|', src.add('&', p, m), q)
    b0 = n if tied else 2*n
    u = [src.add('|', wire(i), src.add('&', q, wire(b0+i))) for i in range(n)]
    left, right = src.fold('|', u[:3]), src.fold('|', u[3:])
    old = src.add('&', left, right)
    root = src.add('&', selector, old)

    def active(word):
        raw = word & 63
        if ((word >> u0) & 3) == 3:
            raw |= (word >> b0) & 63
        return raw

    def high(x):
        return bool((x & 7) & (x >> 3))

    def keep(word):
        return not high(active(word))

    def f(x):
        return bool((x & 7) and (x >> 3) and x.bit_count()-(x & (x >> 3)).bit_count() >= 2)

    def answer(word):
        o, z = (word >> u0) & 3, (word >> (u0+2)) & 3
        return (o == 3 or ((o | z) == 3 and (word >> n) & 63 == 63)) and f(active(word))

    inside = supports(src, root)[0]
    counts = profile(src, root, keep)
    if not tied:
        assert counts[left] == counts[right] == (3, 3, 0)
        assert counts[old] == (1, 1, 1)
        assert all(c <= 3 and misses == int(v == old)
                   for v, (_, c, misses) in counts.items())
        for word in inside[root]:
            x = active(word)
            assert x.bit_count() == 2 and keep(word) == f(x)
        # Tying imposes equality of the two previously separate raw banks.
        for x, a, ports in product(range(64), range(64), range(16)):
            word = x | (a << n) | (a << b0) | (ports << u0)
            assert answer(word) == tied_answer(x, a, ports)
    else:
        for x, a, ports in product(range(64), range(64), range(16)):
            word = x | (a << n) | (ports << u0)
            assert answer(word) == tied_answer(x, a, ports)
            if (ports & 3) == 3 and not x:
                assert answer(word) == f(a)
            if (ports & 3) != 3 and (ports & 3) == (3 ^ (ports >> 2)) and a == 63:
                assert answer(word) == f(x)
        assert any(active(word).bit_count() > 2 for word in inside[root])
    print('tied', tied, 'supports', len(inside[root]), 'old gate', counts[old],
          'new root', counts[root])


def tied_answer(x, a, ports):
    o, z = ports & 3, ports >> 2
    if o != 3 and ((o | z) != 3 or a != 63):
        return False
    y = x | (a if o == 3 else 0)
    return any((y >> i) & (y >> (j+3)) & 1 for i in range(3) for j in range(3) if i != j)


def marker_sets(n):
    full = (1 << n)-1
    cases = [(a, b) for a, b in product(range(full+1), repeat=2) if a | b == full]
    for (left, outside), (other, context) in product(cases, repeat=2):
        if left == other:
            assert left | context == other | outside == full
    assert any(left | context != full for left, _ in cases for _, context in cases)
    print('marker splits', len(cases), 'classes', 1 << n)


if __name__ == '__main__':
    test(False)
    test(True)
    marker_sets(6)
