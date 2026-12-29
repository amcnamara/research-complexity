"""Reconstruct the order from nested thresholds and from cut NOT producers."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from random import Random


def subsequences(m):
    n = 0
    perms = list(permutations(range(m)))
    for labels in product(range(4), repeat=m):
        for cuts in ((1,), (2, 5), (1, 3, 8), tuple(range(1, 3*m+1))):
            records = Counter()
            for p in perms:
                values = [0]
                for x in p:
                    values.append(values[-1]+labels[x])
                output = tuple(x for i, x in enumerate(p)
                               if any(values[i] < t <= values[i+1] for t in cuts))
                records[output] += 1
            for output, count in records.items():
                assert count*factorial(len(output)) <= factorial(m)
                n += 1
    print('threshold subsequences', n)


def random_net(rng, m):
    net = [('x', i) for i in range(m)]
    for i in range(4):
        for _ in range(5):
            a, b = rng.sample(range(len(net)), 2)
            net.append((rng.choice(('and', 'or')), a, b))
        net.append(('not', i, len(net)-1))
    return net


def test(net, m):
    neg = [g[2] for g in net if g[0] == 'not']
    k = len(neg)

    def read(x):
        values, rank = [], 0
        for g in net:
            if g[0] == 'x':
                y = (x >> g[1]) & 1
            elif g[0] == 'not':
                rank = 2*rank+values[g[2]]
                y = 1-values[g[2]]
            else:
                a, b = (values[j] for j in g[1:])
                y = a & b if g[0] == 'and' else a | b
            values.append(y)
        return rank

    # Stop at direct NOTs, even if they have other NOT ancestors.
    deps = []
    for g in net:
        if g[0] == 'x':
            deps.append(set())
        elif g[0] == 'not':
            deps.append({g[1]})
        else:
            deps.append(deps[g[1]] | deps[g[2]])

    def trace(Y, perm=None, bits=None):
        log = {}

        def name(j, z):
            g = net[j]
            if g[0] == 'x':
                return g[1]
            if g[0] == 'not':
                # Constants 1 and 0 have names -1 and m.
                return m if z[g[1]] else -1
            key = (j, tuple(z[i] for i in sorted(deps[j])))
            a, b = (name(t, z) for t in g[1:])
            if perm is None:
                bit = bits[key]
            else:
                def pos(x):
                    return perm.index(x) if 0 <= x < m else x
                bit = pos(a) < pos(b) if g[0] == 'and' else pos(a) > pos(b)
            assert log.setdefault(key, bit) == bit
            return b if bit else a

        decoded = []
        for a, b in zip(Y, Y[1:]):
            i = k - (a ^ b).bit_length()
            prefix = tuple((a >> (k-1-j)) & 1 for j in range(i))
            decoded.append(name(neg[i], prefix))
        return tuple(decoded), log

    records = Counter()
    settings = defaultdict(set)
    rich = 0
    for p in permutations(range(m)):
        Y = [read(0)]
        changed = []
        x = 0
        for j in p:
            x |= 1 << j
            r = read(x)
            assert r >= Y[-1]
            if r > Y[-1]:
                Y.append(r)
                changed.append(j)
        Y = tuple(Y)
        _, log = trace(Y, perm=p)
        output, check = trace(Y, bits=log)
        assert output == tuple(changed) and check == log
        settings[Y].add(len(log))
        hits = Counter(t for t, _ in log)
        if max(hits.values(), default=0) > 1:
            rich += 1
        records[Y, tuple(sorted(log.items()))] += 1
    assert all(len(v) == 1 for v in settings.values())
    for (Y, _), count in records.items():
        assert count*factorial(len(Y)-1) <= factorial(m)
    for h in range(m+1):
        num = sum(c for (Y, _), c in records.items() if len(Y) > h)
        rhs = sum(2**next(iter(q)) for Y, q in settings.items() if len(Y) > h)
        assert num*factorial(h) <= factorial(m)*rhs
    return rich


if __name__ == '__main__':
    subsequences(4)
    # The same final OR selects b before a opens and c after a opens.
    demo = [('x', 0), ('x', 1), ('x', 2), ('not', 0, 0),
            ('and', 3, 1), ('or', 4, 2), ('not', 1, 5)]
    assert test(demo, 3) > 0
    rng = Random(20261229)
    paths = 80*factorial(5)
    many = sum(test(random_net(rng, 5), 5) for _ in range(80))
    assert 0 < many < paths
    print('ordered paths and paths reusing a gate in distinct settings', paths, many)
