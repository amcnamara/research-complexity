"""Finite controls for lower.md. Tables supported on a free orbit."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
from random import Random

from exact import relabel, suffix_size


def free_orbit(u):
    chain = sum(1 << (u*u-1-i*u-i-1) for i in range(u-1))
    out = [relabel(u, chain, p) for p in permutations(range(u))]
    assert len(set(out)) == len(out) == factorial(u)
    return out


def costs(plan, chosen):
    score = opposite = weight = 0
    for x, y, mask in plan:
        if (x in chosen) != (y in chosen):
            score += bool(mask & (1 if x in chosen else 2))
            opposite += bool(mask & (2 if x in chosen else 1))
            weight += mask.bit_count()
    assert score+opposite == weight
    return score, opposite, weight


def oriented_checks():
    n = 4
    pairs = list(combinations(range(n), 2))
    count = 0
    for masks in product(range(4), repeat=len(pairs)):
        plan = [(x, y, m) for (x, y), m in zip(pairs, masks)]
        d = [costs(plan, {i})[2] for i in range(n)]
        for x, y, m in plan:
            assert d[x]+d[y]-costs(plan, {x, y})[2] == 2*m.bit_count()
        count += 1
    return count


def balanced(plan, t, r, rng):
    """Pair each half, use opposite signs on mates, and flip one entire half."""
    order = list(range(t))
    rng.shuffle(order)
    h = t//4
    where = {v: (i//2, (-1)**(i % 2)) for i, v in enumerate(order)}
    C = Counter()
    block = Counter()
    for x, y, m in plan:
        i, a = where[x]
        j, b = where[y]
        if j < i:
            i, j = j, i
        if i < h <= j:
            block[i, j] += 1
            C[i, j] += a*b*m.bit_count()
    isolated = sum(abs(C[c]) for c in C if block[c] == 1)
    right = [rng.choice((-1, 1)) for _ in range(h)]
    dots = [0]*h
    for (i, j), w in C.items():
        dots[i] += w*right[j-h]
    signs = [1 if z >= 0 else -1 for z in dots]+right

    def chosen(flip):
        return {v for v, (i, a) in where.items() if signs[i]*a*(flip if i < h else 1) > 0}

    A, B = chosen(1), chosen(-1)
    assert len(A) == len(B) == t//2
    a = costs(plan, A)[2]
    b = costs(plan, B)[2]
    assert b-a == sum(map(abs, dots))
    err = max(abs(a-r*t), abs(b-r*t))/(r*t)
    return isolated, b-a, err


def free_checks():
    u = 5
    t = len(free_orbit(u))
    # In this control take two whole graph blocks per entry, M = 2N.
    r = Q(2)
    assert t >= 48*r+4
    rng = Random(4820)
    plan = [(v, (v+j) % t, 3) for v in range(t) for j in (1, 17)]
    d = [costs(plan, {v})[2] for v in range(t)]
    assert min(d) == max(d) == 8
    errors = set()
    for i, j in combinations(range(t), 2):
        c = costs(plan, {i, j})[2]
        target = 8*r*(t-2)/t
        errors.add(abs(c-target)/target)
        assert d[i]+d[j]-c in (0, 4)
    assert len(errors) == 2
    trials = [balanced(plan, t, r, rng) for _ in range(128)]
    isolated, jump, err = max(trials, key=lambda row: row[1])
    assert isolated >= r*t/4 and 24**2*jump**2 >= t*t*r and 48**2*r*err**2 >= 1
    print(f"t={t}, r={r}, two-point errors {sorted(errors)}, "
          f"isolated weight {isolated}, cut difference {jump}, balanced error {err}")


def factorial_check():
    # The hypotheses first hold at u=8 for the specified k+3 path.
    good = []
    for u in range(4, 33):
        n = 1 << (u*u)
        r = Q(factorial(suffix_size(n)+1), n)
        if factorial(u) >= 48*r+4:
            good.append(u)
    assert good == list(range(8, 33))
    return good[0], good[-1]


if __name__ == "__main__":
    print("oriented plans", oriented_checks())
    free_checks()
    print("verified consecutive k+3 cases", factorial_check())
