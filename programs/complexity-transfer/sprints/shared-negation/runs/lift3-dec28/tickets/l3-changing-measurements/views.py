"""Small projection, cache, and scale checks for moving record arguments."""
from collections import Counter
from itertools import product
from math import log2

from switches import apply, parity


def leaves(count):
    def ask(x):
        path = [33]
        path.append(9 if parity(x, path[0]) else 99)
        path.append((15, 12, 15, 77)[apply(path, x)])
        return apply(path, x), path

    for x in range(256):
        word, path = ask(x)
        for y in range(256):
            assert (ask(y)[0] == word) == (apply(path, x ^ y) == 0)
            count["leaf pairs"] += 1


def views(count):
    # Names and one previous time are the three projected coordinates.
    # Let A forget the last of them on half the runs. The extra term
    # can use feedback from the time direction and the payload jointly.
    for z, c, lost, offset, feedback in product(range(4), (1, 2, 3), (0, 1),
                                               (0, 1), (1, 2, 3)):
        mask = 3 if lost else 7
        local = {v for v in range(8) if v & mask in (0, 1)}
        assert len(local) == 1 << (1 + lost)
        direction = {v: (v ^ parity(v & 3, z) << 2) for v in range(8)}
        demand = {direction[c]} | {direction[v] for v in local}
        tables = {}
        for x in range(256):
            value = {a: apply((x & 15, x >> 4), a) for a in range(8)}
            key = tuple(value[a] for a in sorted(demand))
            active = frozenset((w, value[direction[w]]) for w in range(8)
                               if ((w ^ c) & mask) ^ parity(feedback, value[direction[w]])
                               == offset)
            for w, y in active:
                assert w ^ c in local
                assert y == value[direction[c]] ^ value[direction[w ^ c]]
            count["memo hits"] += key in tables
            assert tables.setdefault(key, active) == active
            count["empty" if not active else "singleton" if len(active) == 1 else "multiple"] += 1


def growth(count):
    assert -sum(p*log2(p) for p in (5/16, 11/16)) < 0.90
    for ell in (32, 40, 51, 65, 128, 256, 512, 1024):
        P = 1 << ell
        for b in (1, ell, 1 << (ell//12)):
            d = P//(128*b)
            H = 32*b*(b+d.bit_length())
            assert H <= d
            r = (2*d+H-1)//H
            assert 2*d <= r*H <= 3*d
            assert 32*(d*d) - 23*r*H*d <= -14*d*d
            assert 4*d.bit_length()+12 <= H
            L = d//(12*b)
            for l in (0, 1, L//2, L):
                t = 3*l+1
                assert 6*b*d*t + t + (t-l)*(t-10*b*d) < -b*d*t//4
                assert 12*(d-6*b*l-l) >= 5*d
                count["scales"] += 1


if __name__ == '__main__':
    tests = Counter()
    leaves(tests)
    views(tests)
    growth(tests)
    print(dict(tests))
    assert len(tests) == 6 and min(tests.values()) > 0
