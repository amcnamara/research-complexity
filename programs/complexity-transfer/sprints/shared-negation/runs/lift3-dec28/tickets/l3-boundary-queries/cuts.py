"""Check ordered forward and return values on all partitions of small DAGs."""

from itertools import permutations, product
from math import comb


def check(d, ops, arbitrary):
    # Number the A and B raw input pairs for each coordinate consecutively.
    n = 4*d
    side = tuple([0, 0, 1, 1]*d)
    wires = { (src, dst) for dst, (_, *xs) in enumerate(ops, n) for src in xs }
    neg = [i for i, (op, *_) in enumerate(ops, n) if op == '~']
    places = {i: 1 << j for j, i in enumerate(reversed(neg))}

    def run(raw):
        v = list(raw)
        word = 0
        for i, (op, x, *y) in enumerate(ops, n):
            if op == '~':
                word += v[x]*places[i]
                v.append(1-v[x])
            else:
                v.append(v[x] & v[y[0]] if op == '&' else v[x] | v[y[0]])
        return v, word

    if arbitrary:
        for raw in product(range(2), repeat=n):
            assert run(raw)[0][-1] == all((a & c) | (b & e)
                                           for a, b, c, e in zip(*(iter(raw),)*4))
    labels = list(product(range(2), repeat=d))
    matches = {a: tuple(i == bit for x in a for bit in (x, x) for i in range(2))
               for a in labels}
    def crossed(a, b):
        rows = (matches[a], matches[b])
        return run([rows[s][i] for i, s in enumerate(side)])

    v = {a: crossed(a, a)[0] for a in labels}
    t = {(a, b): crossed(a, b)[1] for a in labels for b in labels}
    assert all(crossed(a, b)[0][-1] == (a == b) for a in labels for b in labels)
    paid = max(t[a, b] for a, b in permutations(labels, 2)) > min(t[a, a] for a in labels)
    varying = {i for i, xs in enumerate(zip(*v.values())) if len(set(xs)) > 1}
    ordered = low = rise = feedback = 0
    width = n+len(ops)
    for tail in product(range(2), repeat=len(ops)):
        sides = side+tail
        used = {i for i, j in wires if sides[i] != sides[j]}
        record = {a: tuple(v[a][i] ^ sides[i] for i in sorted(used)) for a in labels}
        mask = sum(price for i, price in places.items() if not sides[i])
        f = len(used & varying)
        width = min(width, f)
        if not paid:
            ka = mask.bit_count()
            h = 2**min(ka, len(places)-ka)
            assert len(set(record.values())) == len(labels)
            assert len(labels) <= h * comb(f, f//2)
        for a, b in permutations(labels, 2):
            if any(x > y for x, y in zip(record[a], record[b])):
                continue
            ordered += 1
            feedback += len({sides[i] for i in used}) == 2
            x, y, z = t[a, a], t[b, b], t[b, a]
            assert z > (y & mask)+(x & ~mask)
            if z <= min(x, y):
                assert x & mask > y & mask and x & ~mask < y & ~mask
                low += 1
            else:
                rise += 1
    print('partitions, ordered, two-way, low, rise, minimum varying',
          2**len(ops), ordered, feedback, low, rise, width)
    return ordered, low, rise, feedback


def local(negate):
    # On singleton choices, XOR(a1,b0) equals intersection.
    ops = []
    def gate(*args):
        ops.append(args)
        return 3+len(ops)
    z, w = (gate('~', 0), gate('~', 3)) if negate else (1, 2)
    ok = gate('&', gate('|', z, w), gate('~', gate('&', z, w)))
    multi = gate('|', gate('&', 0, 1), gate('&', 2, 3))
    live = gate('&', gate('|', 0, 1), gate('|', 2, 3))
    gate('&', live, gate('|', multi, ok))
    return ops


def both_low():
    # Test both matched products through their complements.
    return [('&', 0, 2), ('&', 1, 3), ('~', 4), ('~', 5), ('&', 6, 7), ('~', 8)]


def positive(d):
    ops = []
    for i in range(0, 4*d, 4):
        j = 4*d+len(ops)
        ops.extend([('&', i, i+2), ('&', i+1, i+3), ('|', j, j+1)])
        if i:
            ops.append(('&', j-1, j+2))
    return ops


if __name__ == '__main__':
    for d in (1, 2, 3):
        assert check(d, positive(d), True)[0] == 0
    assert check(1, local(False), True)[2] > 0
    assert check(1, local(True), True)[1] > 0
    ordered, low, rise, feedback = check(1, both_low(), True)
    assert ordered == low == feedback > 0 and not rise
