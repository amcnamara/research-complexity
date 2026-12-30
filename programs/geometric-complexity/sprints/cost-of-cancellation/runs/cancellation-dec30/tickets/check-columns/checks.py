"""Integer checks of the prefix ranks, scalar entropy and masked real arrays."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, prod
from random import Random


def reading(j, u):
    return sum(1 << i for i, v in enumerate(u) if v < j)


def check_tree(points, q):
    """Compute the actual maps at each node. Keep ranks and compare all child pairs."""
    a = len(points[0])
    loads = {u: [] for u in points}
    assert len(loads) == len(points)

    def weight(group):
        return prod(len({reading(j, u) for u in group}) for j in range(1, q+1))

    def visit(group, i, w):
        assert len(group) <= w
        if i == a:
            assert w == len(group) == 1
            return
        children = defaultdict(list)
        for u in group:
            children[u[i]].append(u)
        sizes = {k: weight(c) for k, c in children.items()}
        for l, h in product(children, repeat=2):
            assert 4**abs(h-l)*sizes[l]*sizes[h] <= w*w
        for rank, k in enumerate(sorted(children, key=lambda x: (-sizes[x], x))):
            assert (1 << rank)*sizes[k] <= w
            for u in children[k]:
                loads[u].append(rank)
            visit(children[k], i+1, sizes[k])

    root = weight(points)
    visit(points, 0, root)
    ranks = {tuple(v) for v in loads.values()}
    assert len(ranks) == len(points)
    budget = root.bit_length()-1
    assert max(map(sum, ranks)) <= budget
    assert len(points) <= comb(a+budget, a)
    return root


def grids():
    count = 0
    for a, q in [(1, 9), (2, 2), (3, 1), (4, 1)]:
        grid = list(product(range(q+1), repeat=a))
        for mask in range(1, 1 << len(grid)):
            points = [u for i, u in enumerate(grid) if (mask >> i) & 1]
            check_tree(points, q)
            count += 1
    print("exhaustive subsets", count)
    rng = Random(3079)
    trials = 0
    for a, q in [(2, 5), (3, 4), (4, 3), (7, 2)]:
        grid = list(product(range(q+1), repeat=a))
        for _ in range(60):
            check_tree(rng.sample(grid, rng.randrange(1, min(130, len(grid))+1)), q)
            trials += 1
    print("larger subsets", trials)
    diagonal = [(i,)*8 for i in range(41)]
    assert check_tree(diagonal, 40) == 2**40
    # Multiplication of marginal projection sizes is not a direct path count.
    punctured = [u for u in product(range(9), repeat=2) if u != (0, 0)]
    w = check_tree(punctured, 8)
    assert w == 3*4**7
    # The sharper guess sum log2 projections >= 2*(sqrt(80)-1) fails:
    # Use 3^5 < 2^8 and 80 > (1+(14+8/5)/2)^2.
    assert 3**5 < 2**8 and 80*25 > 44**2
    print("diagonal and punctured square passed")


def scalar(masses):
    """Check S>=H, S>=2M, and 2^H<=1+4S by raising to integer powers.
    If n is the denominator, products below are exactly 2^(nH), 2^(nS)
    represented as ratios. The bit-length floor only weakens the last bound.
    """
    n = sum(masses)
    median = next(i for i in range(len(masses)) if 2*sum(masses[:i+1]) >= n)
    deviation = sum(abs(i-median)*v for i, v in enumerate(masses))
    h_num, h_den = n**n, prod(v**v for v in masses)
    s_num = s_den = 1
    small = prefix = 0
    for v in masses[:-1]:
        prefix += v
        other = n-prefix
        small += min(prefix, other)
        s_num *= h_num
        s_den *= prefix**prefix * other**other
    assert small == deviation
    assert s_num*h_den >= s_den*h_num
    assert s_num >= s_den << (2*small)
    floor = (s_num//s_den).bit_length()-1
    assert h_num*n**n <= h_den*(n+4*floor)**n


def laws():
    count = 0
    for masses in product(range(5), repeat=5):
        if sum(masses):
            scalar(masses)
            count += 1
    for rare in [9, 127, 2047]:
        for values in ([rare, 1], [rare]+[0]*21+[1], [1, 0, rare, 0, 1]):
            scalar(values)
            count += 1
    print("integer mass laws", count)


def decomposition(a, q):
    """Make a valid instance with rescaled off-diagonal triples.
    Every choice of one member per triple is a basis, with possibly
    very different record entropies.
    """
    points = list(product(range(q+1), repeat=a))
    n = len(points)
    gates, triples = [], []

    def add(s, first, second=({}, {})):
        assert set(s) <= {-1, 0, 1}
        assert first[0].keys().isdisjoint(second[0].keys())
        for x, y in [first, second]:
            assert {s[u] for j, u in x}.isdisjoint(s[v] for k, v in y)
        gates.append((s, (first, second)))

    # One gate for the difference of two corresponding bits.
    for j, i in product(range(1, q+1), range(a)):
        s = [int(p[i] < j) for p in points]
        pos = {(j, u): 1 for u in range(n) if s[u]}
        neg = {(j, u): 1 for u in range(n) if not s[u]}
        add(s, (pos, {z: 2**i for z in neg}), (neg, {z: -(2**i) for z in pos}))
    if q >= 2:
        # Legal gate with both branches serving different columns, and its negative.
        s = [int(u == 1) for u in range(n)]
        for c in (-1, 1):
            add(s, ({(1, 0): 1}, {(1, 1): c}), ({(2, 0): 1}, {(2, 1): c}))
        power = 1
        while power < n:
            triples.append(tuple(range(len(gates), len(gates)+3)))
            for c, sign in [(1, [int(u == power) for u in range(n)]),
                            (-3, [(u//power) % 3-1 for u in range(n)]),
                            (2, [int(u == 0) for u in range(n)])]:
                add(sign, ({(1, 0): 1}, {(2, power): c}))
            power *= 3

    table = Counter()
    off = []
    for s, pieces in gates:
        mask = {}
        for x, y in pieces:
            for (j, u), xv in x.items():
                for (k, v), yv in y.items():
                    table[k, v, j, u] += yv*xv
                    if k != j:
                        mask[k, v, j, u] = yv*xv
        off.append(mask)
    for k, v, j, u in product(range(1, q+1), range(n), range(1, q+1), range(n)):
        target = (reading(j, points[u])-reading(j, points[v])) if k == j else 0
        assert table[k, v, j, u] == target
    assert all(len(mask) <= 1 for mask in off)
    union = set().union(*off)
    assert len(union) == len(triples)

    shapes = set()
    for basis in product(*triples):
        assert len(basis) == len(union) and set().union(*(off[g] for g in basis)) == union
        cells = defaultdict(list)
        for u in range(n):
            cells[tuple(gates[g][0][u] for g in basis)].append(u)
        sizes = tuple(sorted(map(len, cells.values())))
        shapes.add(sizes)
        d = len(gates)-len(basis)
        for cell in cells.values():
            active = defaultdict(list)
            for g, (_, pieces) in enumerate(gates):
                for x, y in pieces:
                    xs = {j for j, u in x if u in cell}
                    ys = {j for j, v in y if v in cell}
                    if xs and ys:
                        assert xs == ys and len(xs) == 1 and g not in basis
                        active[next(iter(xs))].append(x)
            assert sum(map(len, active.values())) <= 2*d
            for j in range(1, q+1):
                codes = {}
                for u in cell:
                    code = tuple((j, u) in x for x in active[j])
                    value = reading(j, points[u])
                    assert codes.setdefault(code, value) == value
            assert check_tree([points[u] for u in cell], q) <= 2**(2*d)
        # (q+1) * 2^(-h/a) = (product |cell|^|cell|)^(1/(a*n)).
        assert a**(a*n)*prod(m**m for m in sizes) <= (a+8*d)**(a*n)
    if q >= 2:
        assert (1,)*n in shapes
        assert max(max(z) for z in shapes) >= n-len(triples)
    print("a, q, number of gates, bases, distinct size profiles",
          a, q, len(gates), 3**len(triples), len(shapes))


def cancellation_without_disjointness():
    # Fix a single ordered pair of differently signed words. Without
    # disjoint inputs each slot need not vanish off the matched columns.
    x = y = ((1, 1), (1, -1))
    matrix = [[sum(y[r][k]*x[r][j] for r in range(2))
               for j in range(2)] for k in range(2)]
    assert matrix == [[2, 0], [0, 2]] and all(x[r][0]*y[r][1] for r in range(2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    grids()
    laws()
    for args in [(1, 1), (3, 1), (2, 2), (2, 3), (3, 3)]:
        decomposition(*args)
    cancellation_without_disjointness()
