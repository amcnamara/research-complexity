"""Exact finite accounting of conditional queries, using arbitrary response tables."""
from itertools import product
from collections import Counter


def terms(k):
    # An entry of a truth table indexed by the bit masks x and y.
    cell = lambda x, y: 1 << ((x << k) + y)
    masks = range(1 << k)
    B = [(x, y) for x in masks for y in masks if not x & y]
    assert len(B) == 3**k
    base = [cell(x, y) for x, y in B]
    planted = [cell(x | i, y | i) for x, y in B for i in powers(k)]
    late = [cell(x & ~i, y | i) for x, y in B for i in powers(k)]
    # For fixed y the hidden data are the coordinates absent from y.
    signs = []
    for y in masks:
        items = [(cell(x, y | i), 1 if x & i else -1)
                 for x in masks if not x & y for i in powers(k) if not y & i]
        a = k-y.bit_count()
        assert len(items) == a * 2**a
        signs.append((a, items))
    fluct = [3*y.bit_count()-k for x, y in B]
    assert sum(fluct) == 0 and sum(a*a for a in fluct) == 2*k*len(B)
    return base, planted, late, signs, fluct


def powers(k):
    return [1 << j for j in range(k)]


def check(k):
    base, planted, late, signs, fluct = terms(k)
    seen = Counter()
    length = 1 << k
    for f in range(1 << (length*length)):
        # Distinct rows are the least possible number of messages at this cut.
        w = len({(f >> (x*length)) & ((1 << length)-1) for x in range(length)})
        seen[w] += 1
        p = sum(bool(f & m) for m in planted)
        l = sum(bool(f & m) for m in late)
        b = sum(bool(f & m) for m in base)
        assert l-k*b == sum(z for z, m in zip(fluct, base) if f & m)
        assert (l-k*b)**2 <= 2*k*len(base)**2
        s = 0
        for a, items in signs:
            score = sum(sign if f & m else -sign for m, sign in items)
            # Relax the natural logarithm to the ceiling of the binary log.
            assert score**2 <= 2*a*(w-1).bit_length()*4**a
            s += score
        # Each forced evaluation was counted once per original trit.
        assert 3*s == 2*(p-l)
    print('pairs', k, 'tables by minimum messages', dict(seen))


def control(n):
    # Test the two orders on ANY input with a singleton on one shore.
    # One coin orders the shores, one is an independent fallback.
    def reply(first, second, fallback):
        if first.bit_count() != 1:
            return fallback
        i = first.bit_length()-1
        return int(bool(second & ((1 << i) | (1 << ((i+1) % n)))))
    count = Counter()
    for x, y in product(range(1 << n), repeat=2):
        if 1 not in (x.bit_count(), y.bit_count()):
            continue
        target = any((x >> i) & (y >> j) & 1 for i in range(n)
                     for j in (i, (i+1) % n))
        # Reverse the labels to make the transposed cycle use the same rule.
        rev = lambda z: int(f'{z:0{n}b}'[::-1], 2)
        answers = [reply(u, v, r) for u, v in [(x, y), (rev(y), rev(x))]
                   for r in range(2)]
        hits = answers.count(target)
        assert hits >= 3
        count[hits] += 1
    print('singleton control: number correct of four', dict(count))


if __name__ == '__main__':
    for k in (1, 2):
        check(k)
    control(7)
