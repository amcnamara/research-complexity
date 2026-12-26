"""Exact finite tests for the two samplers, the imperfect lift and spacing."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, lcm
from pathlib import Path
from random import Random
from types import SimpleNamespace
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ge-surplus-minimal'))
from peak import Board, Family, cases, counts, square_error  # noqa: E402
from prices import check_entries  # noqa: E402


def truncation(board, p):
    """Group all draws of the short sampler, with an exact null probability."""
    n = board.n
    units = Counter()
    for r in range(p):
        for holes in product(range(n), repeat=r):
            for coin in product((0, 1), repeat=r):
                if any(b and h in holes[:i] for i, (h, b) in enumerate(zip(holes, coin))):
                    continue
                suffix = tuple(-x for h, b in zip(holes, coin) if b for x in board.holes[h])
                for sign, term in board.numerator():
                    mask = frozenset(term + suffix)
                    if all(-x not in mask for x in mask):
                        units[mask] += sign*(-1)**sum(coin)*(2*n)**(p-1-r)
    budget = Q(23*p, 2)
    total = 23*n*p*(2*n)**(p-1)
    assert sum(map(abs, units.values())) <= total
    return {w: budget*c/total for w, c in units.items() if c}, budget


def draw(v, vec, budget, p):
    """Materialize the small probability table, with signed integer outputs."""
    k = 4*budget**2*(v+2)*4**p
    assert k == int(k) and k/budget == int(k/budget)
    k, den = int(k), int(k/budget)
    size = lcm(*((c/budget).denominator for c in vec.values()))
    masks = list(vec)
    table = []
    for i, w in enumerate(masks, 1):
        slots = vec[w]*size/budget
        assert slots == int(slots)
        table.extend([i if slots > 0 else -i]*abs(int(slots)))
    assert len(table) <= size
    table.extend([0]*(size-len(table)))
    rng = Random(20261226)
    freq = Counter(table[rng.randrange(size)] for _ in range(k))
    sampled = {w: Q(freq[i]-freq[-i], den) for i, w in enumerate(masks, 1)
               if freq[i] != freq[-i]}
    assert sum(map(abs, sampled.values())) <= budget
    dev = max(abs(sampled.get(w, 0)-c) for w, c in vec.items())
    assert dev <= Q(1, 2**p)
    print("trials, denominator, support, coefficient error", k, den, len(sampled), dev)
    return sampled


def evaluate(v, vec):
    den = lcm(*(c.denominator for c in vec.values()))
    values = [0]*(1 << v)
    for w, c in vec.items():
        ones = sum(1 << (x-1) for x in w if x > 0)
        free = ((1 << v)-1) ^ sum(1 << (abs(x)-1) for x in w)
        s = free
        inc = int(c*den)
        while True:
            values[ones | s] += inc
            if not s:
                break
            s = (s-1) & free
    return values, den


def compare(board, exact, p, short):
    v, n = board.inputs, board.n
    if short:
        vec, budget = truncation(board, p)
        for w, c in vec.items():
            assert 0 < c/exact[w] <= 1
        vals, den = evaluate(v, vec)
        holes = [sum(1 << (x-1) for x in h) for h in board.holes]
        for i, z in enumerate(vals):
            occupied = sum(bool(i & h) for h in holes)
            assert (den-z)*(2*n)**p == den*occupied**p
    else:
        vec, budget = exact, Q(ceil(sum(map(abs, exact.values()))))
    sampled = draw(v, vec, budget, p)
    check_entries(board, sampled)
    vals, den = evaluate(v, sampled)
    errors = max(abs(z-den) for z in vals)
    assert 0 < errors*4 <= den
    if short:
        a, b = evaluate(v, vec)
        assert max(abs(x*b-y*den) for x, y in zip(vals, a))*2**p <= b*den
    print("short, inputs, mass, peak, uniform error", short, len(vals),
          sum(map(abs, sampled.values())), max(map(abs, sampled.values())), Q(errors, den))
    return sampled


def check_lift(board, sample):
    """Subtract abh(F-1) before the whole-switch squared-error test."""
    f = Family(board.clauses)
    g = f.guard
    old, split = defaultdict(Q), {}
    for c, key, raw in cases(g, sample):
        w = frozenset(raw)
        if any(-x in w for x in w):
            continue
        assert g.sources[key] <= w and w not in old
        old[w] = c
        start, blocks, z = f.groups[key]
        cuts = ([[*z[:i], *(-q for q in z[i:i+1])] for i in range(len(blocks))]
                if blocks else [[-z[0]], [z[0]]])
        assert sum(Q(1, 2**len(p)) for p in cuts) == 1
        for i, cut in enumerate(cuts):
            assert all(any(-x in other for x in cut) for other in cuts[:i])
            t = w.union(cut)
            assert len(t) == len(w)+len(cut) and t not in split
            assert set(f.triples[start+i]) <= t
            split[t] = (c, start+i)
    all_on = frozenset((g.a, g.b, g.h))
    old[all_on] += 1
    for w, c in sample.items():
        old[w | all_on] -= c
    square_error(SimpleNamespace(inputs=g.N), old)
    counts(f, split)
    # Every shared-prefix failure contributes one. Local failures retain
    # their own parent's coefficient, even for a signed approximate list.
    for bits in product((0, 1), repeat=10):
        a, b, h, *prefix = bits
        alive, first = 1, 0
        for x in prefix:
            first += alive*(1-x)
            alive *= x
        for value in [Q(4, 5), Q(7, 6)]:
            switched = value if a*b*h else 1
            assert first+alive*switched == 1+alive*a*b*h*(value-1)
            assert abs(first+alive*switched-1) <= Q(1, 4)


def spacing():
    # The degree-three center loses every neighbor to a disjoint matching.
    star = [{0, 1, 2}] + [{i, 3+2*i, 4+2*i} for i in range(3)]
    for k in range(1, 5):
        for part in combinations(star, k):
            assert 4*len(set.union(*part)) > 7*k
    assert all(i in star[i+1] for i in range(3)) and not star[0]-set(range(3))
    # A connected string of triangles has n+2 unique holes on n rows.
    # Test all connected intervals before dropping the designated rows.
    chain = [set(range(2*i, 2*i+3)) for i in range(48)]
    kept = {0, 32, 64, 96}
    assert all(abs(a-b) >= 32 for a, b in combinations(kept, 2))
    checks = 0
    for i in range(len(chain)):
        cnt = Counter()
        for j in range(i, len(chain)):
            cnt.update(chain[j])
            t = j-i+1
            assert sum(c == 1 for c in cnt.values()) == t+2
            assert 4*sum(c == 1 and h not in kept for h, c in cnt.items()) >= t
            checks += 1
    print("unspaced failure, spaced intervals", True, checks)


if __name__ == '__main__':
    spacing()
    board = Board(3, True, False)
    exact = board.vector()
    square_error(board, exact)
    print("seed support, mass", len(exact), sum(map(abs, exact.values())))
    compare(board, exact, 2, False)
    short = compare(board, exact, 3, True)
    check_lift(board, short)
