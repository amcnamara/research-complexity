"""Check physical supports, role directions, and the fractional triangle."""
from itertools import combinations, product


def group(i):
    return 2*i, 2*i+1


def edge(i, j):
    return tuple(sorted((i, j)))


def cross(i, j, signs):
    return {edge(a, b): (-1)**((a % 2)*signs[0]+(b % 2)*signs[1])
            for a in group(i) for b in group(j)}


def dot(u, v):
    return sum(x*v.get(i, 0) for i, x in u.items())


def groupings(M, tested):
    base = [group(i) for i in range(M)]
    yield base
    for i, j in combinations(tested, 2):
        for x, y in product([0, 1], repeat=2):
            a, b = base[i][::1-2*x]
            c, d = base[j][::1-2*y]
            switched = base[:]
            switched[i], switched[j] = (a, c), (b, d)
            yield switched


def primary(M):
    # Work throughout at scale L, with signed cross costs.
    L = 16*M*M*(2*M+1)
    prices = [(-1)**d*d for d in range(M+1)]
    checked = 0
    for gs in groupings(M, range(M)):
        for x in product([0, 1], repeat=2*M):
            counts = [x[a]+x[b] for a, b in gs]
            defects = sum((k-1)**2 for k in counts)
            score = L*(sum(x)-2*sum(x[a]*x[b] for a, b in gs))
            support = M*L
            for i, j in combinations(range(M), 2):
                k = prices[min(j-i, M+i-j)]
                support += k
                score += k*counts[i]*counts[j]
            assert 2*(support-score) >= L*defects
            assert (score == support) == (defects == 0)
            checked += 1
    return checked


def placement(N, p):
    # Include the private counters and reference in the physical display.
    l = N.bit_length()
    M = N+1+p*(1+l+l*(l-1)//2)
    r = M-1
    spares = range(N, N+p)
    switches = {(h, i): cross(h, i, (1, 0)) for h in spares for i in range(N)}
    marker = {}
    for i in range(M):
        a, b = group(i)
        marker[a], marker[b] = i+1, -i-1
        for f, value in cross(i, 0 if i == r else r, (1, 0)).items():
            marker[f] = marker.get(f, 0)-(i+1)*value
    assert len({marker[i] for i in range(2*M)}) == 2*M
    for e, D in switches.items():
        assert dot(D, marker) == 0
        assert all(dot(D, W) == 4*int(e == f) for f, W in switches.items())
        assert all(dot(D, cross(i, j, (1, 1))) == 0 for i, j in combinations(range(M), 2))
    trials = 0
    for gs in groupings(M, list(range(N))+[r]):
        # Distinct cost on each group pair, stronger than cyclic repetition.
        row = {edge(*g): -2 for g in gs}
        for k, (I, J) in enumerate(combinations(gs, 2), 1):
            for a, b in product(I, J):
                row[edge(a, b)] = k
        for D in switches.values():
            assert dot(D, row) == 0
            trials += 1
    return trials


def triangle():
    # One reference, one active selector, one payload, three spare groups.
    M = 6
    signs = [1, 1, -1]
    v = {(i, j): signs[i]*signs[j] if j < 3 else -int(i >= 3)
         for i, j in combinations(range(M), 2)}
    # Moment coordinates scaled by four.
    X = {edge(*group(i)): 0 for i in range(M)}
    for (i, j), val in v.items():
        for f, s in cross(i, j, (1, 1)).items():
            X[f] = 1+s*val
    assert all(0 <= a <= 4 for a in X.values())
    for i in range(M):
        for z in range(2*M):
            if z not in group(i):
                assert sum(X[edge(a, z)] for a in group(i)) == 2
    for gs in groupings(M, range(M)):
        for I, J in combinations(gs, 2):
            prod = sum(X[edge(a, b)] for a, b in product(I, J))-4
            assert abs(prod) <= 2*(X[edge(*I)]+X[edge(*J)])
    for i, j in combinations(range(1, M), 2):
        assert 0 <= 1+v[0, i]+v[0, j]+v[i, j] <= 4
    actual = -sum(dot(cross(i, j, (1, 1)), X) for i, j in combinations(range(3, 6), 2))
    assert actual == 12
    assert min(x*y+x*z+y*z for x, y, z in product([-1, 0, 1], repeat=3)) == -1
    return actual//4, 1


if __name__ == "__main__":
    print("primary and relabeled word checks", primary(5))
    print("switch and grouping combinations", placement(4, 3))
    print("triangle lower bound on display, true support", triangle())
