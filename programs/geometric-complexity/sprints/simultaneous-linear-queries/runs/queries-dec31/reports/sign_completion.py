"""Exact tests of the three-sign coupling and correction intervals."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

HALF = F(1, 2)


def signs(n):
    return list(product((-1, 1), repeat=n))


def conditional(law):
    mass = defaultdict(F)
    for word, p in law.items():
        for i in range(len(word) + 1):
            mass[word[:i]] += p
    assert mass[()] == 1
    n = len(next(iter(law)))
    prob = {v: mass.get(v + (1,), 0) / z for v, z in mass.items() if len(v) < n}
    shock = [sum(mass[v] for v, q in prob.items()
                 if len(v) == i and abs(q - HALF) > F(1, 6)) for i in range(n)]
    return prob, shock


def choose_plus(ps, bits):
    if sum(abs(q - HALF) > F(1, 6) for q in ps) >= 2:
        return HALF
    preferred = 1 if sum(ps) >= F(3, 2) else -1
    qs = [p if preferred == 1 else 1 - p for p in ps]
    f, a = sum(qs) / 3, prod(qs)
    assert a <= F(4, 9) and f >= HALF
    t = (HALF - a) / (f - a)
    assert 0 <= t <= 1 and (1 - t)**2 <= 324 * (f - HALF)**2
    k = bits.count(preferred)
    choice = F(1) if k == 3 else F(k, 3) * t
    return choice if preferred == 1 else 1 - choice


def joint(law):
    prob, shock = conditional(law)
    n = len(shock)
    result = {x: defaultdict(F) for x in signs(n)}
    for words in product(law, repeat=3):
        qs = [choose_plus([prob[w[:i]] for w in words], bits)
              for i, bits in enumerate(zip(*words))]
        triple_prob = prod(law[w] for w in words)
        for x in result:
            weight = triple_prob * prod(p if b == 1 else 1-p for p, b in zip(qs, x))
            if weight:
                y = tuple(sum(bits) - b for b, bits in zip(x, zip(*words)))
                result[x][words, y] += weight * 2**n
    assert all(sum(row.values()) == 1 for row in result.values())
    for i, rate in enumerate(shock):
        extreme = sum(w for row in result.values() for (_, y), w in row.items()
                      if abs(y[i]) == 4) / 2**n
        assert extreme <= 3 * rate**2
    return result, shock


def reference(rate, n):
    t = (rate + F(1, n)) / 4
    law = {-4: t/2, -2: (1-t)/4, 0: (1-t)/2, 2: (1-t)/4, 4: t/2}
    assert min(law.values()) >= F(1, 8*n) and sum(law.values()) == 1
    return law


def sample(law, rng):
    # Uniform integers on a common denominator give the exact law.
    d = prod(p.denominator for p in law.values())
    k = rng.randrange(d)
    for v, p in law.items():
        k -= int(d * p)
        if k < 0:
            return v
    raise AssertionError


def table(ref, R):
    rng = Random(104729)
    n = len(ref)
    # A smaller menu than the proof uses. Check the realized choices below.
    return [{tuple(sample(q, rng) for q in ref[start:]) for _ in range(96*n*R)}
            for start in range(n)]


def intervals(good, ref, R, menu):
    n = len(ref)
    value = defaultdict(F)
    for y in good:
        mass = F(1)
        for j in range(n, -1, -1):
            value[y[:j]] += mass
            if j:
                mass *= ref[j-1][y[j-1]]
    total = value[()]
    assert 0 < total <= 1
    # Test all feasible prefixes, even those never chosen.
    jump = {}
    for v in value:
        i = len(v)
        if i == n:
            continue
        stops = set()
        for y in good:
            if y[:i] != v:
                continue
            for j in range(i+1, n+1):
                if j == n or value[y[:j]] >= R * value[v]:
                    stops.add(y[i:j])
                    break
        assert all(value[v+w] <= 8*n*R*value[v] for w in stops)
        mass = sum(prod(ref[i+k][a] for k, a in enumerate(w)) for w in stops)
        assert mass * (8*n*R) >= 1
        hit = [w for w in stops if any(row[:len(w)] == w for row in menu[i])]
        assert hit
        jump[v] = min(hit)
    v, parts = (), []
    while len(v) < n:
        w = jump[v]
        parts.append((0,)*len(v) + w + (0,)*(n-len(v)-len(w)))
        v += w
    assert v in good and total * R**(len(parts)-1) <= 1
    return v, parts


def answer(x, j):
    # Coefficients on the full matrix unit basis. One list for both outputs.
    return tuple(a * (b == j) for a in x for b in range(2))


def run(name, law, R):
    rows, shock = joint(law)
    n = len(shock)
    ref = [reference(r, n) for r in shock]
    menu = table(ref, R)
    cost = {v: 1 + 15 * (v == min(law)) for v in law}
    size, lost, count = 0, 0, 0
    for x, row in rows.items():
        price = lambda a: sum(cost[v] for v in a)
        mean = sum(w*price(a) for (a, _), w in row.items())
        good = {y: a for (a, y) in row if price(a) <= 2*mean}
        assert sum(w for (a, _), w in row.items() if price(a) <= 2*mean) >= HALF
        count += sum(price(a) > 2*mean for a, _ in row)
        y, parts = intervals(good, ref, R, menu)
        size = max(size, len(parts))
        lost += all(4 in map(abs, z) for z in good)
        for j in range(2):
            full = [answer(v, j) for v in good[y]] + [answer(w, j) for w in parts]
            assert tuple(a+b+c-sum(t) for a, b, c, *t in zip(*full)) == answer(x, j)
    print(name, 'targets', len(rows), 'max pieces', size,
          'forced extreme', lost, 'expensive outcomes removed', count)
    return size, lost, count


def stacked():
    # Columns of W are (a_j,b_j,a_j+b_j,c_j) for j=0,1, followed by
    # alpha I_4.  At e_4 the kernel sets both c_j and alpha to zero.
    # Prior to restriction, two blocks attain four independent outputs
    # via two independent alpha coordinates and the first two columns.
    # Test on the four indicated data directions using prices e_1,e_2.
    columns = []
    for i in range(4):
        out = [0]*6
        for t in range(2):
            alpha = int(i == 2+t)
            for j in range(2):
                out[j] += int(i == j and t == 0)
            out[2+t] += alpha
        columns.append(out[:4])
    assert columns == [[int(i == j) for j in range(4)] for i in range(4)]
    words = [(-1, 1), (1, -1), (1, 1)]
    law = {a+b: F(1, 9) for a, b in product(words, repeat=2)}
    rows, shock = joint(law)
    ref = [reference(z, 4) for z in shock]
    R = 14
    menu = table(ref, R)
    fixed = (1, 1, 1, 1)
    # All corrections on all intervals are available before the query.
    store = {(i, w[:k]) for i, values in enumerate(menu) for w in values
             for k in range(1, len(w)+1)}
    lost = 0
    for x, row in rows.items():
        good = {y: triple for triple, y in row}
        y, parts = intervals(good, ref, R, menu)
        for part in parts:
            assert any((0,)*i + w + (0,)*(4-i-len(w)) == part for i, w in store)
        for j in range(2):
            # Both block answers, computed on all eight matrix units.
            old = [answer(tuple(a+1 for a in w), j) for w in good[y]]
            corr = [answer(w, j) for w in parts]
            offset = answer(fixed, j)
            raw = [sum(t)-sum(u) for t, u in zip(zip(*old), zip(*corr))]
            lost += tuple(raw) != answer(x, j)
            assert tuple(v-3*c for v, c in zip(raw, offset)) == answer(x, j)
    assert lost == 32
    print('stacked, 16 requests on eight units, omission of fill fails on 32/32 output maps')


def main():
    stacked()
    fair = {x: F(1, 8) for x in signs(3)}
    joint_fair, _ = joint(fair)
    for row in joint_fair.values():
        residual = defaultdict(F)
        for (_, y), w in row.items():
            residual[y] += w
        assert all(q == prod(HALF if z == 0 else F(1, 4) for z in y)
                   for y, q in residual.items()) and len(residual) == 27
    assert run('fair', fair, 16)[2] > 0
    law = {x: F(1, 8) for x in signs(3) if x[:2] != (1, 1)}
    law[1, 1, 1] = F(1, 4)
    assert conditional(law)[1][-1] == F(1, 4)
    run('one rare forced coordinate', law, 16)
    run('balanced', {v: F(1, 6) for v in signs(4) if sum(v) == 0}, 16)
    size, lost, _ = run('frozen', {(1,)*4: F(1)}, 4)
    assert size == 4 and lost == 15
    # A product of pair equalities hides a rank-three answer in each pair.
    for h in range(1, 6):
        hidden = [x for x in signs(2*h) if all(x[2*i] == x[2*i+1] for i in range(h))]
        assert len(hidden) == 2**h
        for x in hidden:
            assert all((x[2*i] - x[2*i+1]) * (j == k) == 0
                       for i, j, k in product(range(h), range(3), range(3)))
        assert any(x[0] != x[1] for x in signs(2*h))
    print('pair-equality control through 10 signs, rank 3, hidden dimensions 3 to 15')


if __name__ == '__main__':
    main()
