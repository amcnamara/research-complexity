"""Check the actual mask frequencies against the quadratic family using exact integers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def codes(a):
    return [sum(x for j, x in enumerate(a) if b >> j & 1) for b in range(1 << len(a))]


def constants(r):
    a = [2 * 3**j for j in range(r)]
    c = [x*(x+1) for x in a]
    w = sum(2*v+1 for v in c) + sum(2*x*y for x, y in combinations(a, 2))
    reserve = r*r*w
    total = (1 << (r*r+1))*reserve
    return a, c, w, reserve, total


def atoms(r, words):
    # Index marker 0, data 1..r, anchors r+1..2r-2.
    a, c, w, reserve, total = constants(r)
    anchors = set(range(r+1, 2*r-1))
    s = {j: {i for i in range(r) if u >> i & 1}
         for j, u in zip(sorted(anchors), words)}
    out = Counter()

    def add(labels, absent, amount):
        assert amount >= 0
        out[tuple(sorted(set(labels) | (anchors - set(absent))))] += amount

    for i, j in combinations(range(r), 2):
        add([i+1, j+1], [k for k in anchors if j in s[k]], 2*a[i]*a[j])
    for i, x in enumerate(a):
        add([i+1], [], 1)
        delta = {k: (2*int(i in u)-1)*x*x + x
                 + 2*x*sum(a[j]*(int(j in u)-int(i in u)) for j in range(i))
                 for k, u in s.items()}
        for k, y in delta.items():
            assert 0 <= (y if i in s[k] else -y) <= c[i]
        for marker in (False, True):
            thresholds = {k: c[i] + min(y, 0) if marker else max(y, 0)
                          for k, y in delta.items()}
            cuts = sorted({0, *thresholds.values(), c[i]})
            for lo, hi in zip(cuts, cuts[1:]):
                add([i+1, 0] if marker else [i+1],
                    [k for k, t in thresholds.items() if t >= hi], hi-lo)
    assert sum(out.values()) == w
    for j, k in combinations(sorted(anchors), 2):
        missing = sum(v for mask, v in out.items() if j not in mask and k not in mask)
        add([0], [j, k], w-missing)
    for j in sorted(anchors):
        missing = sum(v for mask, v in out.items() if j not in mask)
        add([0], [j], len(anchors)*w-missing)
    add([0], [], reserve+w-sum(out.values()))
    add([], [], total-reserve-w)
    assert sum(out.values()) == total
    assert all(1 <= len(mask) <= r for mask in out)
    return out


def predicted(r, t):
    a, c, w, reserve, total = constants(r)
    h = [reserve+sum(c), *(1+2*x*(sum(a)+1) for x in a), *([total-(r-2)*w]*(r-2))]
    z = {(i+1, j+1): 2*a[i]*a[j] for i, j in combinations(range(r), 2)}
    for i, x in enumerate(a):
        z[0, i+1] = c[i]
        for j, u in enumerate(t, r+1):
            z[i+1, j] = 1+2*x*(sum(a)-u)
    for j, u in enumerate(t, r+1):
        z[0, j] = h[0]-(r-2)*w+u*(u+1)
    for i, j in combinations(range(r+1, 2*r-1), 2):
        z[i, j] = total-2*(r-2)*w+w
    return h, z


def complete(r, h, z):
    f = r+1
    total = constants(r)[-1]
    # One entry per orbit of the uniform fillers.
    cross = [F((r-1)*u-sum(x for e, x in z.items() if j in e), f)
             for j, u in enumerate(h)]
    ff = F(r*(r-1)*total-2*(r-1)*sum(h)+2*sum(z.values()), f*(f-1))
    assert (f-1)*ff+sum(cross) == F((r-1)*(r*total-sum(h)), f)
    entries = [*z.values(), *cross, ff]
    assert min(entries) > 0 and max(entries) <= total
    scale = f*(f-1) * (1 << (2*r*r))
    assert all((F(x)*scale).denominator == 1 for x in entries)
    assert (total*scale).bit_length()+1 <= comb_edges(r)**3//4
    return cross, ff


def comb_edges(r):
    return 3*r*(3*r-1)//2


def check(r, words, values):
    out = atoms(r, words)
    t = [values[u] for u in words]
    h, z = predicted(r, t)
    actual = Counter()
    singles = Counter()
    for mask, v in out.items():
        for j in mask:
            singles[j] += v
        for e in combinations(mask, 2):
            actual[e] += v
    assert dict(actual) == z and [singles[j] for j in range(len(h))] == h
    cross, ff = complete(r, h, z)
    for j in range(len(h)):
        assert (r+1)*cross[j] == sum(v*(r-len(mask)) for mask, v in out.items() if j in mask)
    assert (r+1)*r*ff == sum(v*(r-len(mask))*(r-len(mask)-1) for mask, v in out.items())

    def loss(j, u, pairs):
        selected = [0, *[i+1 for i in range(r) if u >> i & 1], j+r+1]
        return (constants(r)[-1] - sum(h[i] for i in selected)
                + sum(pairs[e] for e in combinations(selected, 2)))

    for j, x in enumerate(t):
        for u, y in enumerate(values):
            assert loss(j, u, z) == (x-y)*(x-y+1)
            assert (loss(j, u, z) == 0) == (words[j] == u)
        bad = t.copy()
        step = F(1, 2**(r*r))
        bad[j] -= step
        bh, bz = predicted(r, bad)
        assert bh == h
        complete(r, h, bz)
        assert loss(j, words[j], bz) == -step*(1-step)


if __name__ == '__main__':
    rng = Random(1701)
    count = positions = perturbed = 0
    for r in (3, 4, 5, 6, 7, 8):
        values = codes(constants(r)[0])
        assert all(b-a >= 2 for a, b in zip(values, values[1:]))
        ids = range(len(values))
        tests = product(ids, repeat=r-2) if r <= 4 else [
            *[(u,)*(r-2) for u in (0, len(values)-1)],
            *(tuple(rng.choices(ids, k=r-2)) for _ in range(25))]
        for words in tests:
            check(r, words, values)
            count += 1
            positions += (r-2)*len(values)
            perturbed += r-2
    print('Genuine laws and complete pair checks', count)
    print('Anchored cut comparisons', positions)
    print('Strict negative displacements', perturbed)
