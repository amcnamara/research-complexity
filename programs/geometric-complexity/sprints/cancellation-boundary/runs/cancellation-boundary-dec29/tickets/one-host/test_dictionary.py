"""Exact replay of reading, cost and face maps. No hard optimization endpoint."""
from collections import Counter
from itertools import combinations, product
from random import Random
from dictionary import (Face, a, binary_reading, labels, prefix, reciprocal, row,
                        switch, switch_score, z)


def dot(weights, values):
    return sum(v*values[k] for k, v in weights.items())


def direct(f, singles):
    """Evaluate the unexpanded penalties directly on a binary input."""
    cost = 0
    for i in labels(f.n):
        s = [singles[prefix(i, t)] for t in range(f.n)]
        r = [singles[b] for b in row(f.n, i)]
        if i in f.I:
            cost += sum(s) + sum((x-y)**2 for x, y in zip(r, r[1:]))
        else:
            cost += s[0] + (1-s[-1]) + sum(
                (v-u-x)**2 for u, v, x in zip(s, s[1:], r))
    return cost + sum((singles[a(i,j)]-singles[a(j,i)])**2
                      for i, j in combinations(f.J, 2))


def choices(I, J):
    if not J:
        yield {}
        return
    j, *others = J
    for i in I:
        for rest in choices(I, others):
            yield {j: i, **rest}
    for k in others:
        for rest in choices(I, [u for u in others if u != k]):
            yield {j: k, k: j, **rest}


def config(f, x, mate):
    """Write the bits directly, without the affine formulas."""
    singles = {}
    for i in labels(f.n):
        ones = 0
        singles[prefix(i, 0)] = 0
        for t, b in enumerate(row(f.n, i), 1):
            singles[b] = x[i] if i in x else int(mate[i] == b[2])
            ones += singles[b]
            singles[prefix(i, t)] = 0 if i in x else ones
    return singles


def reduced(f, x, mate):
    ans = {('x', i): b for i, b in x.items()}
    ans.update({('e', j, k): int(mate[j] == k) for j, k in combinations(f.J, 2)})
    ans.update({('y', j, i): int(mate[j] == i) for j in f.J for i in f.I})
    ans.update({('c', i, k): x[i]*x[k] for i, k in f.C})
    ans.update({('w', i, j): x[i]*int(mate[j] == i) for i, j in f.D})
    return ans


def audit_config(f, x, mate, rng):
    bits = config(f, x, mate)
    full = binary_reading(f.h, bits)
    shown = f.project(full)
    assert set(full)-shown.keys() == (
        {reciprocal(i, k) for i, k in combinations(f.I, 2) if (i,k) not in f.C}
        | {reciprocal(i, j) for i in f.I for j in f.J if (i,j) not in f.D})
    small = reduced(f, x, mate)
    assert direct(f, bits) == f.constant + dot(f.energy, shown) == 0
    assert f.reduce(shown) == small and f.expand(small) == shown
    xor = switch(shown, to_xor=True)
    assert switch(xor, to_xor=False) == shown
    assert xor == f.project(switch(full, to_xor=True))
    # Linear tests with signed 71-bit coefficients on the entire retained list.
    w = {k: rng.randrange(-2**70, 2**70) for k in f.keep}
    c = {k: rng.randrange(-2**70, 2**70) for k in f.take}
    assert dot(w, shown) == dot(f.reduce_score(w), small)
    assert dot(c, small) == dot(f.expand_score(c), shown)
    for flag, src, dst in [(True, shown, xor), (False, xor, shown)]:
        factor, target = switch_score(w, to_xor=flag)
        assert factor*dot(w, src) == dot(target, dst)
    v, threshold = f.expose_then_score(w, -17)
    assert dot(v, full)-threshold == dot(w, shown)+17
    return shown


def test_family(n, I, D, count):
    f = Face(n, I, D)
    rng = Random(311)
    responses = []
    for b in product(range(2), repeat=len(I)):
        x = dict(zip(f.I, b))
        for mate in choices(f.I, f.J):
            responses.append(audit_config(f, x, mate, rng))
    assert len({tuple(v.values()) for v in responses}) == len(responses) == count
    print(n, len(f.I), len(f.keep), len(f.take), count)
    return f, responses


def controls():
    for n, size in [(4, 3), (6, 15), (8, 105)]:
        test_family(n, list(labels(n)), None, 2**n)
        f, resp = test_family(n, [], None, size)
        if n == 4:
            # A single negative auxiliary weight leaves exactly two tied matchings.
            w = {z(prefix(1, 1), prefix(1, 2)): -1}
            assert f.reduce_score(w)['e', 1, 2] == -1
            assert Counter(dot(w, r) for r in resp) == {0: 2, -1: 1}
            assert all(dot(w, r) == -r[a(1, 2)] for r in resp)
    for D in (None, set(), {(2,1), (2,3), (5,4), (5,6)}):
        test_family(6, [2, 5], D, 172)
    f, _ = test_family(4, [1, 4], {(1,2)}, 20)
    rng = Random(91)
    # Compare the expanded penalty to squares even off the intended face.
    w = {k: rng.randrange(-5,6) for k in f.keep}
    v, b = f.expose_then_score(w, 0)
    feasible = binary_reading(f.h, config(f, {1: 1, 4: 0}, {2: 1, 3: 1}))
    # The zero, singleton and pair inputs determine the whole quadratic.
    bits = f.h['bits']
    for size in range(3):
        for ones in combinations(bits, size):
            mask = {u: int(u in ones) for u in bits}
            full = binary_reading(f.h, mask)
            assert f.constant + dot(f.energy, full) == direct(f, mask)
    for name in f.take:
        basis = {k: int(k == name) for k in f.take}
        assert dot(w, f.expand(basis)) == f.reduce_score(w)[name]
        assert f.reduce(f.expand(basis)) == basis
    for _ in range(1000):
        bits = {u: rng.randrange(2) for u in f.h['bits']}
        full = binary_reading(f.h, bits)
        cost = direct(f, bits)
        assert f.constant + dot(f.energy, full) == cost
        if cost:
            assert dot(v, full)-b < dot(w, feasible)
    # A fixed penalty one admits a false tie, e.g. pure bit face and +s_0.
    g = Face(4, labels(4))
    bad = {u: int(u == prefix(1, 0)) for u in g.h['bits']}
    assert bad[prefix(1, 0)] - direct(g, bad) == 0
    assert 2*bad[prefix(1, 0)] - direct(g, bad) > 0


def first_port_order():
    n, I = 22, [1, 2, 3, 4]
    rng = Random(309)
    faces = [Face(n, I, {(i, 5+3*(i-1)+t) for i in I for t in range(d)})
             for d in (2, 3)]
    f, g = faces
    assert set(g.keep)-set(f.keep) == {reciprocal(i, 7+3*(i-1)) for i in I}
    assert f.energy == g.energy
    samples = 0
    for b in product(range(2), repeat=4):
        x = dict(zip(I, b))
        for u in range(3):
            mates = {j: (j-5)//3+1 if j <= 16 else 4 for j in f.J}
            if u == 1:
                mates.update({5: 22, 22: 5, 12: 16, 16: 12})
            if u == 2:
                mates = {j: 1 for j in f.J}
            small, big = (audit_config(model, x, mates, rng) for model in faces)
            assert f.project(big) == small
            samples += 1
    print("22-row coupled tests", samples, len(f.keep), len(g.keep))


if __name__ == "__main__":
    print("n bit_rows shown reduced configurations")
    controls()
    first_port_order()
