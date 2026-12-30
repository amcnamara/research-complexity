"""Finite checks on the dense mask. No optimization on general instances."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import sys

# Historical polynomial and port lists. The note pins these inputs.
prior = Path(__file__).resolve().parents[5] / "cancellation-boundary" / "runs"
sys.path.insert(0, str(prior / "cancellation-boundary-dec29" / "tickets" / "aggregate-faces"))
from arrays import Moments, Rows, add, cells, mul, scale, value, var  # noqa: E402


def occupation(form, external):
    """The historical variables were vacancies. The physical bits now store usage."""
    def replace(i):
        return add({(): 1}, scale(-1, var(i))) if i in external else var(i)
    result = Counter()
    for key, coeff in form.items():
        term = {(): coeff}
        for i in key:
            term = mul(term, replace(i))
        result.update(term)
    return {key: val for key, val in result.items() if val}


def components(rows):
    # Allocate a distinct vertex to each retained bit and each flag.
    # Contract link symbols into edges. Unused exit flags are local leaves.
    adj = defaultdict(set)

    def join(a, b):
        adj[a].add(b)
        adj[b].add(a)

    for i in range(rows.m):
        join((i, 1), (i, 0))
        join((i, 2), (i, 0))
        adj[i, 3]
    for a, b in rows.links:
        join(a, b)
    assert max(map(len, adj.values())) <= 2
    endpoints = set(rows.ext.values())
    assert len(endpoints) == len(rows.ext)
    left = set(adj)
    attached = 0
    while left:
        visit = [left.pop()]
        for a in visit:
            visit.extend(adj[a] & left)
            left.difference_update(adj[a])
        assert sum(len(adj[a]) for a in visit) == 2*(len(visit)-1)
        assert len(visit) <= 8
        n = len(set(visit) & endpoints)
        assert n <= 1
        attached += n
    assert attached == len(endpoints)


def check_rows(rows, state, matching):
    x = {b: state[i] for i, copies in rows.copy.items() for b in copies}
    flags = {v: x[v[0]] for v in rows.allbound}
    for v in rows.ext.values():
        flags[v] = 1-x[v[0]]
    pairs = [(rows.ext[0, a], rows.ext[1, b]) for a, b in matching]
    for a, b in rows.links:
        if a in flags:
            assert flags[a] == flags[b]
        flags[a] = flags[b]
        if not flags[b]:
            pairs.append((a, b))
    deg = Counter(v for pair in pairs for v in pair)
    assert set(deg) <= set(flags)
    assert all(flags[v] + deg[v] == 1 for v in flags)
    assert all(x[v[0]]*flags[v] == state[i]*state[j] for (i, j), v in rows.readers.items())
    endpoints = set(rows.ext.values())
    old = 0
    for b, a in rows.allbound:
        y = flags[b, a]
        if a == 3:
            old += x[b] + y
        elif (b, a) in endpoints:
            old += 1-x[b]-y+2*x[b]*y
        else:
            old += x[b]+y-2*x[b]*y
    u = sum(x[b]*flags[b, 3] for b in x)
    assert old == 2*u and u >= 4*len(matching)
    if not matching:
        assert old == 0 and not any(x.values())
    return u


def test(p):
    model = Moments(p)
    rows = Rows(model)
    components(rows)
    external = set(model.external.values())
    g, v, h = [occupation(f, external) for f in (model.g, model.v, model.height)]
    assert set(key for f in (g, v, h) for key in f if len(key) == 2) == set(model.pairs)
    visits = 0
    records = {}
    for t in range(p+1):
        for a, b in product(combinations(range(p), t), permutations(range(p), t)):
            matching = tuple(zip(a, b))
            for c in range(2*p if t else 1):
                visits += 1
                state = model.encode(matching, c)
                for i in external:
                    state[i] ^= 1
                assert value(g, state) == 0
                variance = value(v, state)+sum((i+j)**2 for i, j in matching)
                assert variance == sum((i+j-c)**2 for i, j in matching)
                height = value(h, state)
                assert height == t*(t+1)//2
                if not variance:
                    u = check_rows(rows, state, matching)
                    assert matching not in records
                    records[matching] = height, u

    groups = cells(p)
    assert len(records) == 1+sum(2**len(group)-1 for group in groups)
    faces = set()
    for orders in product(*(permutations(group) for group in groups)):
        ranks = {e: i+1 for order in orders for i, e in enumerate(order)}
        tied = set()
        for matching, (height, u) in records.items():
            score = height - sum(ranks[e] for e in matching)
            assert score <= 0
            # All simultaneous perturbations of magnitude <= 1.
            if matching:
                assert score + len(matching) - u < 0
            if not score:
                tied.add(matching)
        assert len(tied) == 1+p*p
        assert tied == {tuple(sorted(order[:k])) for order in orders for k in range(len(order)+1)}
        faces.add(frozenset(tied))
    assert len(faces) == prod(factorial(len(group)) for group in groups)
    print(f"p={p}, labels={rows.m}, selectors checked={visits}, arrays={len(records)}, faces={len(faces)}")


def check_cubic():
    # Count idle centers by number paired rather than first-row recurrence.
    def idle(r):
        return sum(comb(r, 2*j)*factorial(2*j)//(2**j*factorial(j))*4**(r-2*j)
                   for j in range(r//2+1))
    assert (idle(6), idle(3)) == (8671, 76)
    assert (2**6+4*2**3, idle(6)+4*idle(3)) == (96, 8975)
    # For the fixed negative aggregate coefficient, the two signs of the
    # assigned-edge price admit the claimed equality cases.
    for x, y, pair in product(range(2), repeat=3):
        if y+pair > 1:
            continue
        wrong = 1-y-pair
        negative = x - pair - 2*x*y - 2*wrong
        assert negative <= 0
        assert (negative == 0) == (pair == x and y == 1-x)
        positive_cost = 2*x*y + 2*wrong
        assert positive_cost >= 0
        assert (positive_cost == 0) == (not wrong and (not x or pair))


def check_counts():
    # Burton's complementary-index formula versus the two parity cases.
    # phi**b = a + c*phi. Compare integers after isolating the radical.
    a, c = 1, 0
    cases = 0
    for b in range(1, 257):
        a, c = c, a+c
        for r in range(2, b):
            k = r//2
            bound = comb(b-(r+1)//2, b-r) + comb(b-(r+2)//2, b-r)
            if r % 2:
                assert bound == 2*comb(b-k-1, k)
            else:
                assert bound == comb(b-k, k)+comb(b-k-1, k-1)
            diff = 2*(bound-a)-c
            assert diff <= 0 or diff**2 <= 5*c**2
            cases += 1
    print(f"dual face bounds checked={cases}")


def check_grid():
    # All diagonal subsets at p=2. Use corners of both shifted integer
    # cubes and endpoints in a coarse even grid, including its boundary.
    p, d = 2, 4
    j = 4096*d**4*p**2
    t = 32*d*p*j
    radius = (p+1)*t
    assert j*j >= 64*d**3*radius
    def excess(z):
        return max(0, *(t-u for u in z), 3*t-z[1]-z[2])
    count = 0
    for center in [(t, t, 2*t, t), (t, 2*t, t, t)]:
        for delta in product([j, 2*j], repeat=d):
            x = tuple(a+b for a, b in zip(center, delta))
            assert excess(x) == 0
            for y in product(range(0, radius+1, t), repeat=d):
                mid = tuple((a+b)//2 for a, b in zip(x, y))
                assert 2*excess(mid) <= max(0, excess(y)-j)
                count += 1
    print(f"integer midpoint triples checked={count}")


if __name__ == "__main__":
    assert __debug__
    check_cubic()
    for side in (2, 4):
        test(side)
    for j in range(3, 7):
        components(Rows(Moments(2**j)))
    print("K4 counts, common aggregate price and path partition through p=64 passed")
    check_counts()
    check_grid()
