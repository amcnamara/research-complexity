"""Exact checks for the two directions. Run with python3 -B check.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random


def permanent3(a):
    return sum(a[i] * a[3+j] * a[6+k] for i, j, k in permutations(range(3)))


def rounding():
    # Check binary Bregman, then extend the affine majorant
    # B(j) <= (j+1)/2 for 0 <= j <= 3 using fair coin rounding.
    binary = {}
    for a in product(range(2), repeat=9):
        value = permanent3(a)
        deg = [sum(a[i::3]) for i in range(3)]
        assert value**6 <= prod(factorial(j)**(6//j) if j else 0 for j in deg)
        assert 8*value <= prod(1+j for j in deg)
        binary[a] = value
    n = 0
    for w in product(range(3), repeat=9):
        choices = [((0,), (0, 1), (1,))[x] for x in w]
        total = sum(binary[a] for a in product(*choices))
        value = permanent3(w)
        assert 8*total == value * 2**w.count(1)
        assert 8*value <= prod(2 + sum(w[i::3]) for i in range(3))
        n += 1
    print("binary and weighted permanents:", len(binary), n)


def offsets():
    for p in (3, 5, 7, 11, 13, 17, 19):
        plane = list(product(range(p), repeat=2))
        for s, t in combinations(range(1, p), 2):
            assert {((y-s*x) % p, (y-t*x) % p) for x, y in plane} == set(plane)
    # All horizontal and vertical binary weight functions for one
    # layer and one letter, p=3, with both available slopes.
    plane = list(product(range(3), repeat=2))
    n = 0
    for a, b in product(product(range(2), repeat=3), repeat=2):
        f = [3*a[(y-x) % 3]-sum(a) for x, y in plane]
        g = [3*b[(y-2*x) % 3]-sum(b) for x, y in plane]
        z = [i+j for i, j in zip(f, g)]
        assert sum(f) == sum(g) == sum(i*j for i, j in zip(f, g)) == 0
        assert sum(i*i for i in z) == sum(i*i for i in f+g)
        for v in product(range(2), repeat=9):
            inner = sum(i*j for i, j in zip(z, v))
            assert inner**2 <= sum(i*i for i in z)*sum(v) <= 2*9**2*3**2
            n += 1
    print("affine averaging tests:", n)


def aligned():
    # Two of three layers and six of nine transversals are active, all
    # using the same 24 letters. Their union has size 24, so the table
    # of constraints really admits permutations.
    h = 27
    d = F(24, h)
    a = [F(1, 3) + (F(2, 3)/d if i < 24 else 0) for i in range(h)]
    b = a[:]
    assert sum(a) == sum(b) == h
    mean = sum(x*y for x, y in zip(a, b))/h
    assert mean == 1 + F(4, 9)*(1/d-1) > 1
    assert prod(a)*prod(b) < 1
    assert 2*9 + 6*3 - 2*6 == 24
    compatible = factorial(24)*factorial(3)
    weighted = compatible / d**36
    assert F(compatible, factorial(h)) == F(1, comb(27, 3))
    assert weighted < factorial(h)
    print("aligned lists: mean of products", mean, "permutation fraction", F(1, comb(27, 3)))

# Literal protocol for the 27-row geometry, using zero-based letters.
N = 27
ROWS = frozenset(range(N))
LAYERS = [tuple(range(9*c, 9*c+9)) for c in range(3)]
VERTICAL = [tuple(9*c+v for c in range(3)) for v in range(9)]
HORIZONTAL = [tuple(9*c+3*x+(t*x+j) % 3 for x in range(3))
              for c, t, j in product(range(3), (1, 2), range(3))]
BATCHES = HORIZONTAL + VERTICAL
# Each list excludes a disjoint pair. Ten candidate pairs suffice for
# any nine letters, four for any three letters, even with repetitions.
LISTS = [ROWS - {2*i, 2*i+1} for i in range(10)]


def choices(layers, verticals):
    for c in layers:
        yield LAYERS[c], 10
    for v in verticals:
        yield VERTICAL[v], 4


def supplier(word, layers, verticals):
    name = 0
    for block, radix in choices(layers, verticals):
        need = {word[u] for u in block}
        pick = next(i for i in range(radix) if need <= LISTS[i])
        name = name * radix + pick
    assert 0 <= name < 10**2 * 4**6 < 2**N
    return name


def observer_state(name, layers, verticals):
    lists = {}
    for block, radix in reversed(list(choices(layers, verticals))):
        name, pick = divmod(name, radix)
        lists[block] = LISTS[pick]
    assert name == 0
    return lists


def observer(lists, req, table):
    # Extend the selected partial assignment to even parity. When no
    # relevant list is present the default is the all-zero table.
    u = req[0]
    block = VERTICAL[u % 9] if req in VERTICAL else LAYERS[u // 9]
    if len(req) == 1 and block not in lists:
        block = VERTICAL[u % 9]
    if block not in lists:
        return 0
    keep = lists[block]
    extension = table & sum(1 << i for i in keep)
    if extension.bit_count() % 2:
        extension |= 1 << min(ROWS - keep)
    return extension & ((1 << (N-1)) - 1)


def reader(report, letters):
    assert 0 <= report < 2**(N-1)
    table = report | ((report.bit_count() % 2) << (N-1))
    return tuple((table >> i) & 1 for i in letters)


def protocol():
    assert len(set(BATCHES)) == N
    assert Counter(u for s in BATCHES for u in s) == Counter({u: 3 for u in ROWS})
    assert max(Counter(pair for s in BATCHES for pair in combinations(s, 2)).values()) == 1
    requests = BATCHES + [(u,) for u in range(N)]
    words = [list(range(N)), [26]*N, [u % 3 for u in range(N)],
             [(u//9 + u % 9) % 2 for u in range(N)]]
    ones = 2**N-1
    tables = [0, ones, ones//3]
    draws = list(product(combinations(range(3), 2), combinations(range(9), 6)))
    count = 0
    for word in words:
        hits = Counter()
        for layers, verticals in draws:
            # The same name is used across all tables and requests.
            name = supplier(word, layers, verticals)
            lists = observer_state(name, layers, verticals)
            assert all(word[u] in keep for block, keep in lists.items() for u in block)
            for req in requests:
                u = req[0]
                selected = ((req not in VERTICAL and u//9 in layers) or
                            (req not in HORIZONTAL and u % 9 in verticals))
                letters = [word[u] for u in req]
                for table in tables:
                    decoded = reader(observer(lists, req, table), letters)
                    truth = tuple((table >> i) & 1 for i in letters)
                    assert not selected or decoded == truth
                    hits[req, table] += decoded == truth
                    count += 1
        for req in requests:
            target = F(8, 9) if len(req) == 1 else F(2, 3)
            assert F(hits[req, ones], len(draws)) == target
            assert all(F(hits[req, table], len(draws)) >= target for table in tables)
    print("full protocol:", len(draws), "draws,", count, "tests, batch 2/3, singleton 8/9")


def corrected():
    # Adversarially coordinate lists by using the same padding order.
    # Plant a permutation and mark up to one miss per active line.
    rng = Random(27)
    n = 0
    for r, trial in product((12, 18, 24), range(25)):
        x = rng.sample(range(N), N)
        cap = F(N, r)
        w, marks = {}, {}
        for s in BATCHES:
            active = trial == 0 or rng.randrange(3) != 0
            if active:
                miss = rng.choice(s) if trial == 0 or rng.randrange(2) else None
                keep = {x[u] for u in s if u != miss}
                allowed = sorted(ROWS - {x[u] for u in s})
                keep.update(allowed[:r-len(keep)])
                assert len(keep) == r
                marks[s] = {u for u in s if x[u] not in keep}
                assert len(marks[s]) == int(miss is not None)
                w[s] = [cap * (i in keep) for i in range(N)]
            else:
                w[s] = [F(1)] * N
        assert all(sum(row) == N for row in w.values())

        def hits(lines):
            return sum(3 - len(marks[s]) for s in lines if s in marks)

        incidence = [(u, VERTICAL[u % 9], s) for u in range(N)
                     for s in HORIZONTAL if u in s]
        along = [F(0)] * N
        for i in range(N):
            a = sum(w[s][i] for s in HORIZONTAL) / len(HORIZONTAL)
            b = sum(w[v][i] for v in VERTICAL) / len(VERTICAL)
            raw = fixed = F(0)
            for u, v, s in incidence:
                raw += w[v][i] * w[s][i]
                g = F(1) if u in marks.get(v, ()) else w[v][i]
                f = F(1) if u in marks.get(s, ()) else w[s][i]
                fixed += g*f
                if i == x[u]:
                    along[u] += g*f/2
            assert (raw/(2*N) - a*b)**2 <= cap**4/2
            assert abs(fixed - raw)/(2*N) <= 2*cap**2/3
        assert prod(along)**2 >= cap**(2*hits(VERTICAL) + hits(HORIZONTAL))
        n += 1
    print("simultaneous charges and corrections:", n, "records,", n*N, "columns")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    rounding()
    offsets()
    aligned()
    corrected()
    protocol()
