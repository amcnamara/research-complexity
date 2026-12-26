"""Tests of the selected wiring argument, independent of the entropy estimate."""
from fractions import Fraction
from itertools import product
from math import prod


def sub(x, y):
    return x & ~y == 0


def high(w):
    return bool(w & 3) and bool(w & 12)


def slot(w):
    return {1: 0, 2: 1}.get(w >> 4)


def target(pairs, roles, w):
    i = slot(w)
    if i is None:
        return w >> 4 == 3
    x, y = pairs[i]
    if roles >> i & 1:
        return high(w) or sub(x, w & 15)
    return high(w) and not sub(w & 15, y)


def reply(pairs, roles, w):
    f = target(pairs, roles, w)
    return high(w) and f, high(w) or f


def marked(pairs, roles, w):
    i = slot(w)
    if i is None:
        return 0
    x, y = pairs[i]
    if roles >> i & 1:
        return (1 << i) if high(w) and sub(w & 15, y) else 0
    return (1 << i) if not high(w) and sub(x, w & 15) else 0


def patch_test(pairs):
    checked = 0
    drops = 0
    table = {(r, w): reply(pairs, r, w) for r in range(4) for w in range(64)}
    for (r, w), (a, b) in table.items():
        f = target(pairs, r, w)
        assert (a or (b and not high(w))) == f
        assert ((w >> 4 == 3) or a or (b and bool(w >> 4 & r))) == f
    for lo in range(64):
        for hi in range(64):
            if not sub(lo, hi):
                continue
            for r, s in product(range(4), repeat=2):
                checked += 1
                a, b = table[r, lo]
                c, d = table[s, hi]
                if (a and not c) or (b and not d):
                    drops += 1
                    assert r & ~s & (marked(pairs, r, lo) | marked(pairs, s, hi))
    return checked, drops


def tag_test(pairs):
    # Exchange the two addresses in the first query. Its result may change
    # both the address and the data of the next query by positive gates.
    partial, remote, tested = 0, 0, 0
    for add, erase, wire in product((0, 1, 4, 5, 15), (0, 3, 12, 15), range(5)):
        predictions = {}
        for r in range(4):
            marks = 0
            answers = []
            for i in range(2):
                bit = r >> i & 1
                raw = pairs[i][1-bit]
                u = (16 << (1-i)) | (raw & erase) | add
                a, b = reply(pairs, r, u)
                v = (16 << i) | (32 if a else 0) | raw | (12 if b else 0)
                c, d = reply(pairs, r, v)
                ans = (a, b, c, d, (b and c) or a)[wire]
                answers.append(ans)
                remote += bool(marked(pairs, r, u))
                marks |= marked(pairs, r, u) | marked(pairs, r, v)
            tag = (marks, marks & r)
            partial += sum(ans == (r >> i & 1) for i, ans in enumerate(answers)) == 1
            for i, ans in enumerate(answers):
                if ans == (r >> i & 1):
                    assert predictions.setdefault((tag, i), ans) == ans
                    tested += 1
    return partial, remote, tested


def matchings(ports):
    if not ports:
        yield ()
    else:
        for i in range(1, len(ports)):
            for rest in matchings(ports[1:i]+ports[i+1:]):
                yield ((ports[0], ports[i]),)+rest


def probabilities():
    checks = 0
    for n in range(2, 13, 2):
        family = list(matchings(tuple(range(n))))
        for z in range(n//2+1):
            good = sum(all(i >= z or j >= z for i, j in mat) for mat in family)
            expect = prod(Fraction(n-z-i, n-2*i-1) for i in range(z))
            assert Fraction(good, len(family)) == expect
            checks += 1
    return checks


def decode():
    # Two rows on four original variables, then one raw copy per variable.
    labels = (0, 1, 2, 3, 0, 2, 1, 3, 0, 1, 2, 3)
    ports = [sum(1 << j for j, x in enumerate(labels) if x == i) for i in range(4)]

    def project(x):
        return sum(1 << j for j, i in enumerate(labels) if x >> i & 1)

    def guard(z):
        return high(z) or high(z >> 4)

    def decoder(z):
        return sum(1 << i for i, p in enumerate(ports)
                   if sub(p, z) or (guard(z) and p & z))

    assert all(decoder(project(x)) == x for x in range(16))
    for z in range(1 << len(labels)):
        assert guard(project(decoder(z))) == guard(z)
        assert all(sub(decoder(z), decoder(z | 1 << j)) for j in range(len(labels)))
    return 1 << len(labels)


if __name__ == "__main__":
    pairs = [(x, i | j) for i in [1, 2] for j in [4, 8] for x in (i, j)]
    worlds = list(product(pairs, repeat=2))
    print("ordered comparisons, drops", *map(sum, zip(*(patch_test(p) for p in worlds))))
    print("partial passes, remote marks, decoded bits", *map(sum, zip(*(tag_test(p) for p in worlds))))
    print("matching identities, decoder words", probabilities(), decode())
