"""Finite checks for the state bound and the separate indexed sampling argument."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt
from random import Random


def dictionary(words):
    # Compile once. There is no access to words during a scan.
    prefixes = {(): 0}
    edges = {}
    terminals = set()
    for word in words:
        for j, b in enumerate(word):
            q = prefixes[word[:j]]
            nxt = prefixes.setdefault(word[:j+1], len(prefixes))
            edges[q, b] = nxt
        terminals.add(prefixes[word])
    assert len(prefixes) <= 1 + len(words) * len(words[0])

    def scan(tape):
        state = 0
        crossed = Counter()
        for head, letter in enumerate(tape):
            state = edges.get((state, letter))
            if state is None:
                return False
            crossed[head] += 1
        assert max(crossed.values()) == 1 and sum(crossed.values()) == len(tape)
        return state in terminals

    return scan


def small_domain():
    # All truth tables on four inputs, with at most one gate. Either convention
    # gives this same catalogue. Only the layout dimensions are miniature.
    inputs = [tuple(i >> bit & 1 for i in range(16)) for bit in range(4)]
    wires = inputs + [(0,) * 16, (1,) * 16]
    yes = set(wires) | {tuple(1-x for x in a) for a in wires}
    for a, b in product(wires, repeat=2):
        yes.add(tuple(x & y for x, y in zip(a, b)))
        yes.add(tuple(x | y for x, y in zip(a, b)))

    counts = Counter()
    for support, q in ((tuple(range(8, 16)), 4), ((8, 9, 14, 15), 2)):
        m = len(support)
        outside = set(range(16)).difference(support)

        def lift(data):
            table = [0] * 16
            for i, bit in zip(support, data, strict=True):
                table[i] = bit
            return tuple(table)

        def balanced(data):
            return all(sum(data[j:j+q]) == q//2 for j in range(0, m, q))

        profile = [d for d in product(range(2), repeat=m) if balanced(d)]
        no = [d for d in profile if lift(d) not in yes]
        chosen = no[::2]
        match = dictionary(chosen)
        for word in product(range(2), repeat=16):
            complement_zero = not any(word[j] for j in outside)
            mask = tuple(word[j] for j in support)
            fast = complement_zero and match(mask)
            result = False if fast else word in yes
            assert result == (word in yes)
            assert fast == (complement_zero and mask in chosen)
            counts['full inputs'] += 1
            if complement_zero and balanced(mask):
                counts['comparison inputs'] += 1
                counts['positive comparisons'] += word in yes
                counts['fast negatives'] += fast
                counts['other negatives'] += word not in yes and not fast
            if not complement_zero and mask in chosen and word in yes:
                # A projection match alone is insufficient.
                counts['false rejections avoided'] += 1
        assert len(chosen) and len(chosen) < len(no)
    assert min(counts.values()) and counts['positive comparisons']
    return dict(counts)


def parameters():
    count = 0
    for d, length in product((9, 16, 33, 65), (128, 256, 1024)):
        n = d * length  # mu = 1/d
        z = (1 << length) * length
        q = 1 << ((z.bit_length() - 1) // 2 - 8)
        t = isqrt(q*q // n)
        h = q * (q // t)
        r = 32768 * n
        m = ((32*z + q - 1) // q)*q
        assert 32*z <= m <= 33*z < 1 << (n-1)
        assert q > (1 << 30)*n and q >= n*n
        assert (33*z) * (1 << 24) * n < z*q
        assert r.bit_length() <= h
        assert (33*z + 1)*r + 1 < 1 << (n-1)
        assert (33*z)*n + n < 1 << (n-1)
        assert h + 1 < z//120
        count += 1
    # The constants for the two sampling tests involve the number of
    # preselected machines as an extra factor, not the cost of a single table.
    assert Fraction(1, 10) - Fraction(1, 24) == Fraction(7, 120)
    assert Fraction(4096, 20) - 132 > 70
    assert Fraction(16384, 20) - 396 > 420
    return count


def products():
    # A shift of the width-w blocks commutes with the half-row translation.
    rng = Random(8241)
    counts = Counter()
    for q, w in ((8, 2), (8, 4), (16, 4)):
        half = q // 2
        words = [left + tuple(1-b for b in left)
                 for left in product(range(2), repeat=half)]
        for shift in range(w):
            starts = [(shift + j) % q for j in range(0, q, w)]
            assert all((s + half) % q in starts for s in starts)
            blocks = [[tuple(x[(s+d) % q] for d in range(w))
                       for s in starts] for x in words]
            for _ in range(250):
                sets = [{b for b in product(range(2), repeat=w) if rng.randrange(4)}
                        for _s in starts]
                total = intersection = 1
                for j, a in enumerate(sets):
                    total *= len(a)
                    if j < len(sets)//2:
                        other = sets[j + len(sets)//2]
                        intersection *= sum(tuple(1-b for b in x) in other for x in a)
                actual = sum(all(b in a for b, a in zip(row, sets, strict=True))
                             for row in blocks)
                assert actual == intersection and actual**2 <= total
                counts['products'] += 1
                counts['nonempty'] += bool(actual)
                counts['wrapping'] += bool(shift)
    return dict(counts)


if __name__ == '__main__':
    print(small_domain())
    print('exact parameter cases', parameters())
    print(products())
