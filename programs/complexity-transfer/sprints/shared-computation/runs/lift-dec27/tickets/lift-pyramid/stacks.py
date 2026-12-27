"""Block rank formula and explicit short pebble schedules. No proof search."""
from itertools import product
from random import Random


def subsets(a):
    b = a
    while True:
        yield b
        if not b:
            return
        b = (b-1) & a


def rank(cols, p):
    rows = {}
    for raw in cols:
        v = list(raw)
        for i in range(len(v)):
            u = v[i]
            if u % p == 0:
                continue
            if i not in rows:
                rows[i] = [a * pow(u, -1, p) % p for a in v]
                break
            v = [(a-u*b) % p for a, b in zip(v, rows[i])]
    return len(rows)


def columns(coeff, variables, m, p):
    # Coefficients indexed by omitted sites, stored by matrix column.
    size = 1 << variables
    values = [list(sum(coeff[size-1-u], ())) for u in range(size)]
    for i in range(variables):
        for s in range(size):
            if s >> i & 1:
                values[s] = [(a+b) % p for a, b in zip(values[s], values[s ^ (1 << i)])]
    r, c = len(coeff[0][0]), len(coeff[0])
    for y in product(range(1 << m), repeat=variables):
        outputs = [sum(((y[j] >> x[j]) & 1) << j for j in range(variables))
                   for x in product(range(m), repeat=variables)]
        for i in range(c):
            yield [a for z in outputs for a in values[z][r*i:r*(i+1)]]


def check_ranks():
    rng = Random(27)
    tests = 0
    for b, m in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
        for p in (2, 3, 5):
            for trial in range(6):
                coeff = []
                for s in range(1 << b):
                    use = int((trial % 2 == 0 or s) and rng.randrange(3) != 0)
                    coeff.append(tuple(tuple(use*rng.randrange(p) for _ in range(3))
                                       for _ in range(2)))
                if trial % 2:
                    assert all(not any(col) for col in coeff[0])
                dims = [rank((col for t in subsets(a) for col in coeff[t]), p)
                        for a in range(1 << b)]
                expect = sum(d*(m-1)**(b-a.bit_count()) for a, d in enumerate(dims))
                assert rank(columns(coeff, b, m, p), p) == expect
                tests += 1
    print("full block ranks, size 3 by 2", tests)


def check_stacks(n):
    b = n*(n+1)//2
    sites = [1 << i for i in range(b)]
    children = {}
    for t in reversed(range(n)):
        for x in range(t+1):
            i = t*(t+1)//2+x
            children[sites[i]] = () if t == n-1 else (sites[i+t+1], sites[i+t+2])
    records = []
    visits = 0
    for a in range(1 << b):
        depth = {}
        for v, pair in children.items():
            depth[v] = 0 if v & a else 1 + max((depth[w] for w in pair), default=0)
        k = max(depth.values())
        records.append((a, k))
        # The family includes the vertex and both successors of each path vertex.
        def buffers(v, levels, prior):
            u = prior | v | sum(children[v])
            yield u
            if levels > 1:
                for w in children[v]:
                    yield from buffers(w, levels-1, u)

        family = {u for v in sites for u in buffers(v, k+1, 0)}
        assert all(u.bit_count() <= 2*(k+1)+1 for u in family)
        assert len(family) <= b*(2**(k+1)-1)

        def add(t, v, path):
            if v & t:
                return t, []
            path |= v | sum(children[v])
            assert path in family
            assert t & ~(a | path) == 0
            seq = []
            s = t
            for w in children[v]:
                s, moves = add(s, w, path)
                seq += moves
            # Reverse the preparatory moves without disturbing the new pebble.
            return t | v, seq + [(v, path)] + seq[::-1]

        for start in subsets(a):
            present = start
            for v in [v for v in children if v & a] + [1]:
                target, seq = add(present, v, 0)
                for w, path in seq:
                    assert all(r & present for r in children[w])
                    assert (present | w) & ~(a | path) == 0
                    present ^= w
                assert target == present
            assert present & 1
            visits += 1
    assert visits == 3**b
    for m in (2, 3):
        weights = [(m-1)**(b-a.bit_count()) for a, _ in records]
        assert sum(weights) == m**b
        half = next(j for j in range(n+1)
                    if 2*sum(w for w, (_, k) in zip(weights, records) if k <= j) >= m**b)
        print("side", n, "m", m, "half threshold", half, "schedules", visits)


if __name__ == "__main__":
    check_ranks()
    for side in (2, 3, 4):
        check_stacks(side)
