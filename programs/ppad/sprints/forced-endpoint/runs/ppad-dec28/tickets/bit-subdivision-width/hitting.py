"""Finite checks of the concentration lemma. A literal is (digit, flip);
digit -1 denotes a constant. Codes are shown in little endian order."""
from collections import Counter
from itertools import product
from random import Random


def ceiling(a, b):
    return (a+b-1)//b


def value(field, bits):
    return sum((bits[x] ^ sign) << j for j, (x, sign) in enumerate(field))


def concentrate(rows):
    w = len(rows[0])
    v = 1 << w
    left = {i: {x for x, _ in field if x >= 0} for i, field in enumerate(rows)}
    k = len(set.union(*left.values()))
    assigned = {-1: 0}
    cost = 0
    stages = 0
    while left:
        t = max(len(group) for group in left.values())
        take = []
        touched = set()
        for i, group in left.items():
            if len(group) == t and group.isdisjoint(touched):
                take.append(i)
                touched.update(group)
        assert len(touched) == t*len(take)
        assert all(len(group - touched) < t for i, group in left.items() if i not in take)
        options = {}
        for i in take:
            js = sorted(left[i])
            opts = {}
            for a in product((0, 1), repeat=t):
                setting = dict(zip(js, a))
                word = value(rows[i], assigned | setting)
                assert word not in opts
                opts[word] = setting
            assert len(opts) == 1 << t
            options[i] = opts
        budget = 1 if t == w else ceiling(v*t, (w-t)*(1 << t))
        spent = 0
        for _ in range(budget):
            if not options:
                break
            counts = Counter(a for opts in options.values() for a in opts)
            x = max(counts, key=counts.get)
            assert counts[x]*v >= len(options)*(1 << t)
            for i in list(options):
                if x in options[i]:
                    assigned.update(options.pop(i)[x])
            spent += 1
            assert len(options)*(v+spent*(1 << t)) <= len(take)*v
        assert len(options)*w <= len(take)*(w-t)
        for opts in options.values():
            assigned.update(next(iter(opts.values())))
        cost += spent + len(options)
        for i in take:
            del left[i]
        for group in left.values():
            group.difference_update(touched)
        stages += 1
    size = len({value(field, assigned) for field in rows})
    assert len(assigned) == k+1 and stages <= w+1
    assert size <= cost and (cost-len(rows))*w+k <= 8*v+w*w
    return size, k


def run():
    cases = 0
    # All three-field templates of width two, two shared variables, both signs.
    literals = list(product((-1, 0, 1), (0, 1)))
    for terms in product(literals, repeat=6):
        rows = [terms[i:i+2] for i in range(0, 6, 2)]
        got, _ = concentrate(rows)
        best = min(len({value(field, {-1: 0, 0: a, 1: b}) for field in rows})
                   for a, b in product((0, 1), repeat=2))
        assert best <= got
        cases += 1
    print('all templates', cases)
    rng = Random(5123)
    mixed = 0
    for w in range(3, 10):
        for _ in range(25):
            n = rng.randrange(1 << (w-1), (1 << w)+1)
            pool = rng.randrange(w, w*n)
            rows = [[(rng.randrange(pool) if rng.randrange(6) else -1, rng.randrange(2))
                     for _ in range(w)] for _ in range(2*n)]
            concentrate(rows)
            mixed += 1
    print('larger templates', mixed)
    # The address term can be sharp. Use m fixed first arguments and 4m
    # variable words, each aligned to one of two disjoint ranges.
    for p in range(2, 9):
        m = 1 << p
        n = 5*m//2
        w = (n-1).bit_length()
        fixed = lambda x: [(-1, x >> j & 1) for j in range(w)]
        def field(i, side):
            return [(i*p+j, 0) for j in range(p)] + fixed(side*m)[p:]
        a = [[fixed(i), field(i, 1)] for i in range(m)]
        a += [[field(j, 0), field(j+1, 1)] for j in range(m, 4*m, 2)]
        rows = [x for pair in a for x in pair]
        _, k = concentrate(rows)
        # All variable fields in side 1 could be concentrated on one
        # additional name. The m fixed fields require at least m names.
        assert len(rows) == 2*n and k == 4*m*p
        zero = {-1: 0} | dict.fromkeys(range(k), 0)
        assert len({value(x, zero) for x in rows}) == m+1
    print('two-range layouts', 7)


if __name__ == '__main__':
    run()
