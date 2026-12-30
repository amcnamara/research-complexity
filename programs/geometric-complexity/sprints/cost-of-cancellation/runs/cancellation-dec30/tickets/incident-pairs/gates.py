"""Small exact checks of the McCormick vertex and adjoint statements.
The replay fixes four nodes. Integer scales avoid floating point.
"""
from itertools import combinations, product

N = 4
I = range(N)
E = tuple(combinations(I, 2))
D = N+len(E)


def edge(i, j):
    return N+E.index(tuple(sorted((i, j))))


def vertex(v):
    # Complete graph form of the fractional vertex criterion.
    half = {i for i in I if v[i] == 0}
    for k, (i, j) in enumerate(E, N):
        if i in half and j in half:
            if v[k] == 0:
                return False
        elif v[k] != v[i]*v[j]:
            return False
    return not half or any(v[edge(i, j)]*v[edge(i, k)]*v[edge(j, k)] == -1
                           for i, j, k in combinations(half, 3))


def recognizer(y):
    """Only min/max and affine operations on the prices. Saturated
    signed tags implement the Boolean circuit near a ternary pattern.
    """
    tau = max(map(abs, y))
    dist = max(min(abs(x-tau*t) for t in (-1, 0, 1)) for x in y)
    tags = [{t: max(-tau, min(tau, 2*tau-4*abs(x-t*tau)))
             for t in (-1, 0, 1)} for x in y]
    positive = [a[1] for a in tags]
    zero = [a[0] for a in tags]
    flags = [-z for z in zero]
    root = []
    empty = tau
    for i in I:
        root.append(min(empty, zero[i]))
        empty = min(empty, flags[i])
    spoke = [max([root[j]]+[min(root[i], positive[edge(i, j)])
                            for i in I if i != j]) for j in I]

    def same(x, y):
        return max(min(x, y), min(-x, -y))

    checks, bad = [], []
    signs = list(positive[:N])
    for k, (i, j) in enumerate(E, N):
        h = min(zero[i], zero[j])
        both = min(flags[i], flags[j])
        diff = -same(flags[i], flags[j])
        bad.append(min(h, -same(positive[k], same(spoke[i], spoke[j]))))
        checks.append(max(min(h, -zero[k]), min(diff, zero[k]),
                          min(both, -zero[k], same(positive[k], same(positive[i], positive[j])))))
        signs.append(same(positive[k], both))
    return min(tau-8*D*dist, min(checks), max([empty]+bad)), signs, flags[:N]


def dot(y, v):
    return sum(a*b for a, b in zip(y, v, strict=True))


def circuit(y, truth):
    """Evaluate the splice, then transpose the actual selected rows.
    The mask and the existing exact support are input ports. Their
    adjoints must vanish on all certified regions.
    """
    margin, signs, flags = recognizer(y)
    values, parents, coeffs = [], [], {}

    def node(value, deps=()):
        values.append(value)
        parents.append(deps)
        return len(values)-1

    def add(*terms):
        return node(sum(values[i]*a for i, a in terms), terms)

    def hinge(x, name):
        z = node(max(0, values[x]), [(x, int(values[x] > 0))])
        coeffs[name] = z
        return z

    def switch(x, g, key):
        return add((hinge(add((x, 1), (g, 1)), (key, 1)), 1),
                   (hinge(g, (key, -1)), -1))

    raw = [node(x) for x in y]
    supplied, guard = node(truth), node(max(0, margin))
    orient = [node(2*x) for x in signs]
    status = [node(2*N*x) for x in flags]
    u = [add((switch(x, g, k), 2), (x, -1))
         for k, (x, g) in enumerate(zip(raw, orient, strict=True))]
    parts = []
    for i in I:
        v = add((u[i], 1), *((u[k], 1) for k, ij in enumerate(E, N) if i in ij))
        parts.append(switch(v, status[i], D+i))
    candidate = add(*((p, 1) for p in parts), *((a, -1) for a in u[N:]))
    lo, hi = add((supplied, 1), (guard, -1)), add((supplied, 1), (guard, 1))
    mid = add((lo, 1), (hinge(add((candidate, 1), (lo, -1)), 'lower'), 1))
    ans = add((hi, 1), (hinge(add((hi, 1), (mid, -1)), 'upper'), -1))
    assert values[ans] == truth
    adj = [0]*len(values)
    adj[ans] = 1
    for k in reversed(range(len(values))):
        for p, a in parents[k]:
            adj[p] += a*adj[k]
    # The normalized coefficient includes the slot choice. A dormant
    # hinge may have nonzero incoming adjoint but passes none to its gap.
    return (tuple(adj[i] for i in raw), [adj[i] for i in [supplied, guard]+orient+status],
            {k: adj[i]*int(values[i] > 0) for k, i in coeffs.items()})


def check_branch(y, v, vertices):
    values = [dot(y, x) for x in vertices]
    assert max(values) == dot(y, v) and values.count(max(values)) == 1
    slope, masked, coeffs = circuit(y, max(values))
    assert slope == v and not any(masked)
    t = [abs(x) for x in v[:N]]
    amp = t+[t[i]+t[j]-1 for i, j in E]
    assert coeffs["lower"] == 1 and coeffs["upper"] == -1
    for sign in (-1, 1):
        for k in range(D):
            assert coeffs[k, sign] == sign*(amp[k]+v[k])
        for i in I:
            assert coeffs[D+i, sign] == sign*t[i]


def binary_readings(vertices):
    # Readings anchored at the empty word and prescribed in {0,1}
    # at each singleton and doubleton. Evaluate on all vertices.
    keep = 0
    for bits in product(range(2), repeat=D):
        g = bits[:N]+tuple(bits[k]-bits[i]-bits[j] for k, (i, j) in enumerate(E, N))
        if all(dot(g, x) in (0, 2) for x in vertices):
            assert not any(g)
            keep += 1
    assert keep == 1


def main():
    vertices = []
    for v in product((-1, 0, 1), repeat=D):
        assert (recognizer(v)[0] > 0) == vertex(v)
        if vertex(v):
            vertices.append(v)
    assert len(vertices) == 104
    halves = [tuple(t+1 for t in v[:N])+
              tuple((v[k]+1+v[i]+v[j])//2 for k, (i, j) in enumerate(E, N))
              for v in vertices]
    binary_readings(halves)
    tests = 0
    for v in vertices:
        base = tuple(64*D*t for t in v)
        for a in range(2*D+1):
            y = tuple(x+(int(a == i)-int(a == i+D)) for i, x in enumerate(base))
            check_branch(y, v, vertices)
            tests += 1
    print("ternary patterns", 3**D, "vertices", len(vertices), "adjoint checks", tests,
          "anchored affine candidates", 2**D)


if __name__ == "__main__":
    main()
