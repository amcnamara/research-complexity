"""Check the common column sets for disjunctions of dependent equations."""
from itertools import product
from math import pi, sin, sqrt
from random import Random
from prime import independent


def restrict(a, ix):
    return [a[i] for i in ix]


def rank(rows, ix, p):
    base = []
    for a in rows:
        x = restrict(a, ix)
        if independent(base+[x], p):
            base.append(x)
    return len(base)


def check_slots():
    rng = Random(500)
    tests = updates = dep = sparse = 0
    for p, copies in product((3, 5), (2, 3)):
        for _ in range(6):
            # Establish the distance against old rows by finding enough
            # disjoint private sets of columns for each new row separately.
            n = 130
            w = 3
            fresh = list(range(n))
            slots = [[] for _ in range(copies)]
            rows, groups = [], []
            for i in range(3):
                fresh = fresh[1:]  # reserve an extra sparse position
                sparse += 1
                a, b = [[rng.randrange(p) for _ in range(n)] for _ in range(2)]
                group = [a, b, [(x+y) % p for x, y in zip(a, b)]]
                assert not independent(group, p)
                dep += 1
                for v in group:
                    cursor = 0
                    for _ in range(copies*w):
                        test = []
                        while rank(rows+[v], test, p) == rank(rows, test, p):
                            test.append(fresh[cursor])
                            cursor += 1
                old = rows[:]
                rows.extend(group)
                groups.append(group)
                for slot in slots:
                    size = len(slot)
                    for j in fresh[:]:
                        if rank(rows, slot+[j], p) > rank(rows, slot, p):
                            slot.append(j)
                            fresh.remove(j)
                    assert len(slot) - size <= w
                    assert rank(rows, slot, p) == rank(rows, slot+fresh, p)
                    for v in group:
                        assert rank(old+[v], slot, p) > rank(old, slot, p)
                    updates += 1
                    # May omit any group when choosing the equations.
                    for choose in product(*([None]+g for g in groups)):
                        assert independent([restrict(v, slot) for v in choose if v is not None], p)
                        tests += 1
    return updates, tests, dep, sparse


def span(rows, n, p):
    return {tuple(sum(t*a for t, a in zip(coeff, col)) % p for col in zip(*rows))
            for coeff in product(range(p), repeat=len(rows))} if rows else {(0,)*n}


def quotient():
    rng = Random(47)
    small = large = 0
    for p, n, lim in ((3, 5, 2), (2, 6, 2), (3, 6, 3)):
        space = list(product(range(p), repeat=n))
        near = [v for v in space if sum(int(a != 0) for a in v) < lim]
        assert len(near) <= p**(2*lim)
        for _ in range(60):
            old, eq = [rng.sample(space, rng.randrange(1, 4)) for _ in range(2)]
            previous = span(old, n, p)
            enlarged = span(old+eq, n, p)
            reps = [r for r in near if r in enlarged]
            seen = {tuple((x+y) % p for x, y in zip(r, v)) for r in reps for v in previous}
            if enlarged != seen:
                large += 1
                continue
            small += 1
            d = rank(old+eq, range(n), p) - rank(old, range(n), p)
            assert p**d * len(previous) == len(enlarged)
            assert d <= 2*lim
            pivots = []
            for r in reps:
                if rank(old+pivots+[r], range(n), p) > rank(old+pivots, range(n), p):
                    pivots.append(r)
            support = {i for v in pivots for i, x in enumerate(v) if x}
            assert len(pivots) == d and len(support) <= 2*lim**2
            assert rank(old, set(range(n))-support, p) == rank(old+eq, set(range(n))-support, p)
    return small, large


def point_bound():
    checks = 0
    for p, bias, w in product((3, 13, 97, 1019), (1/64, 1/4, 1/2), (1, 2, 4)):
        e = 4096*w*w
        mass = sum((1-4*bias*(1-bias)*sin(pi*i/p)**2)**(e/2) for i in range(p))/p
        assert mass <= 1/p + 8/sqrt(e) + 1e-11
        if p >= 4*w:
            assert mass*w < 0.5
        checks += 1
    return checks


if __name__ == "__main__":
    print("slots, choices, dependent groups, reserved positions", check_slots())
    print("short quotient, far projection", quotient())
    print("point bound", point_bound())
