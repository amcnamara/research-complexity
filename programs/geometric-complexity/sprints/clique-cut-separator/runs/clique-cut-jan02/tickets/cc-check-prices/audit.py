"""Exact controls for the independent check. Standard library only."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial

SIGNS = (-1, 1)


def half(n):
    return [(1,) + x for x in product(SIGNS, repeat=n-1)]


def rows(n):
    for e in combinations(range(n), 3):
        for p in half(3):
            yield tuple(zip(e, p))


def match(r, x):
    return len({x[i]*s for i, s in r}) == 1


def physical(x):
    return tuple(s*v for v in x for s in (1, -1))


def add(pairs, t, weight):
    assert weight > 0 and len(set(t)) == 3
    for ij in combinations(sorted(t), 2):
        pairs[ij] += weight


def lift(n, r):
    """Integer units 1/(8n) before normalizing the law."""
    e = dict(r)
    pairs = Counter()
    for i, j in permutations(range(n), 2):
        w = 4*n - n*((i in e) and (j in e)) + 2*((i in e)-(j in e))
        for b in (0, 1):
            add(pairs, (2*i, 2*i+1, 2*j+b), w)
    for flip in SIGNS:
        add(pairs, [2*i+(s == flip) for i, s in r], 4*n)
    mass = 8*n*n*(n-1) - 4*n
    assert sum(pairs.values()) == 3*mass
    for i, j in combinations(range(2*n), 2):
        if i//2 == j//2:
            assert pairs[i, j] == 8*n*(n-1)-12
        else:
            coeff = e.get(i//2, 0)*e.get(j//2, 0)*(-1)**(i+j)
            assert pairs[i, j] == 8*n + 2*n*coeff
    return mass, pairs


def twice_loss(mass, pairs, x):
    return 2*mass - sum(w for (i, j), w in pairs.items() if x[i] != x[j])


def background(n):
    pairs = Counter()
    for j, triple in enumerate(combinations(range(n), 3)):
        add(pairs, triple, 1 << j)
    return (1 << comb(n, 3))-1, pairs


def geometric():
    readings = 0
    for n in range(3, 7):
        for r in rows(n):
            mass, pairs = lift(n, r)
            for x in half(n):
                assert twice_loss(mass, pairs, physical(x)) == 16*n*match(r, x)
                readings += 1
    codes = 0
    for m in range(6, 13):
        mass, pairs = background(m)
        values = {twice_loss(mass, pairs, x) for x in half(m)}
        assert min(values) > 0 and len(values) == 2**(m-1)
        codes += len(values)
    print("lift readings, distinct codes across tests", readings, codes)


def columns(n, s):
    """Enumerate all restrictions by permuting each layer after the first."""
    counts = Counter()
    base = tuple((i, 1) for i in range(n))
    layers = [tuple(zip(p, es)) for p in permutations(range(n))
              for es in product(SIGNS, repeat=n)]
    nonzero = [x for x in product((-1, 0, 1), repeat=n) if any(x)]
    for parts in product(layers, repeat=s-1):
        indices = base + sum(parts, ())
        for x in nonzero:
            counts[tuple(t*x[i] for i, t in indices)] += 1
    trials = (factorial(n)*2**n)**(s-1)
    assert max(counts.values()) * n**(s-1) <= trials
    print("layers, width, trials, maximum survivors for one column",
          s, n, trials, max(counts.values()))


def degree_two():
    """u=3, s=2, D=2, m=25, M=2. Two layers of opposite literals."""
    n = 12
    outer = ((0, 1), (6, -1), (1, 1))
    inner = ((0, 1), (3, -1), (2, 1))
    bg_mass, bg = background(25)
    mass, t0 = lift(n, outer)
    _, t1 = lift(n, inner)

    def net(p, i, j):
        return sum((-1)**(a+b)*p[tuple(sorted((2*i+a, 2*j+b)))] for a,b in product((0,1), repeat=2))

    def tests(p):
        a = net(p, 0, 6)
        b = sum(net(p, i, j) for i in (0, 6) for j in (3, 9))
        return a*b, p[0, 24]

    assert tests(t0) == (0, 0)
    for r in rows(3):
        _, tr = lift(n, r)
        target = Counter({ij: 9*t0[ij]+3*t1[ij]+tr[ij] for ij in t0})
        assert tests(target) == (27*(8*n)**2, 0)
        # Choose the tiny perturbation only after building the signed copy.
        perturb = Counter({ij: 100*bg_mass*target[ij]+bg[ij] for ij in bg})
        assert min(tests(perturb)) > 0
        mixed_values = set()
        for x in half(3):
            w = physical(x*4)+(1,)
            mark = match(r, x)
            assert twice_loss(13*mass, target, w) == 16*n*mark
            loss = twice_loss((1300*mass+1)*bg_mass, perturb, w)
            if not mark:
                assert loss > 0
                mixed_values.add(loss)
        assert len(mixed_values) == 3
    print("quadratic sign and vanishing spare coordinate", len(list(rows(3))), "rows")


def rectangle(n):
    """Every maximal positive rectangle comes from an intersection of supports."""
    words = half(n)
    supports = [sum(1 << j for j, x in enumerate(words) if match(r, x))
                for r in rows(n)]
    masks = {(1 << len(words))-1}
    for mask in supports:
        masks |= {mask & v for v in masks}
    cap = max(v.bit_count()*sum((v & w) == v for w in supports) for v in masks)
    assert 8*cap <= 5*len(words)
    if n >= 5:
        assert 8*cap == 5*len(words)
    print("bits, support intersections, maximum area", n, len(masks), cap)


def signed(n, positive):
    """Attack the counting step on signed data only, without asserting a lift."""
    X = half(n)
    R = list(rows(n))
    total, z = background(2*n)
    code = [twice_loss(total, z, physical(x))//2 for x in X]
    assert min(code) > 0 and len(set(code)) == len(X)
    C = comb(n, 3)
    # Reserve a set of words at which all mixed rows avoid drops.
    # Bring k to the largest integer strictly below the finite threshold.
    reserve = (8*C-1)//5 - (n*(n-1)+1+2*(n > 6))
    assert 0 <= reserve < len(X)
    cube = [tuple(0 if j < reserve else 2 if x[a]*x[b] == sg else -1
                  for j, x in enumerate(X))
            for a, b in combinations(range(n), 2) for sg in SIGNS]
    keys = [(a, b, sg) for a,b in combinations(range(n), 2) for sg in SIGNS]
    cube.append(code)
    spike = [0 if j < reserve else ((-1)**j)*10**180 for j in range(len(X))]
    if n > 6:
        cube.extend([spike, [-v for v in spike]])
    cube.extend([int(j == v) for j in range(len(X))] for v in range(reserve))
    k = len(cube)
    assert 5*k < 8*C
    upper = max(map(max, cube))
    L = k*total*upper
    delta = total if positive else 0
    assert k*upper*delta < 6*L
    drops = Counter()
    bad = set()
    for row in R:
        signs = dict(row)
        coeff = [L*int(signs.get(a, 0)*signs.get(b, 0) == sg) for a,b,sg in keys]
        coeff.append(int(positive))
        if n > 6:
            coeff.extend([L, L])
        coeff.extend(6*L*match(row, X[v]) for v in range(reserve))
        active = [j for j, c in enumerate(coeff) if c]
        for j,x in enumerate(X):
            mono = match(row, x)
            income = sum(coeff[i]*cube[i][j] for i in active)
            assert income == 6*L*mono + (code[j] if positive else 0)
            hits = [i for i in active if k*upper*coeff[i] >= 6*L and cube[i][j] > 0]
            neg = [i for i in active if cube[i][j] < 0]
            if mono:
                assert hits
            else:
                assert not hits or neg
                for i in neg:
                    drops[row, i] += 1
                    bad.add(j)
    assert bad == set(range(reserve, len(X)))
    assert 8*C*(len(X)-len(bad)) <= 5*k*len(X)
    assert 8*C*len(X) <= 5*k*len(X) + 8*C*len(R)*k*max(drops.values())
    print("bits, leakage, factors, good, maximum common count", n, positive, k, reserve, max(drops.values()))


if __name__ == "__main__":
    geometric()
    for size, layers in ((3,2), (4,2), (3,3)):
        columns(size, layers)
    degree_two()
    for size in range(3, 8):
        rectangle(size)
    for size in (6, 7, 8):
        for pos in (False, True):
            signed(size, pos)
    for size in range(32, 300):
        assert 2**(size//2) >= 4*comb(size, 3)
