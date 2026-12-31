"""Exact geometry and shared-flow tests. Only fixed finite test configurations."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
from sections import H, fields
from replay import dot


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(z, x):
    return tuple(z*a for a in x)


def sub(x, y):
    return add(x, scale(-1, y))


def total(xs):
    zs = list(xs)
    return tuple(sum(a) for a in zip(*zs))


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * a * det([q[:i]+q[i+1:] for q in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def low_test():
    k = 3
    columns = [H(u) for u in product((0, 1), repeat=k)]
    basis = [H(tuple(int(i in f) for i in range(k))) for f in fields(k)]
    n = len(basis)
    assert abs(det(basis)) == 1
    base = 16*factorial(n)
    shift = total(scale(base**(i+1), x) for i, x in enumerate(basis))
    units = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    gens = [shift] + [add(shift, e) for e in units]
    for flat in combinations(columns, n-1):
        signs = [det(list(flat)+[g]) for g in gens]
        assert min(signs) > 0 or max(signs) < 0
    print("bottom mask: all 28 six-word spans avoided by all 8 generators")


def high_test():
    k = 4
    for m in (1, 37, 2**200):
        a = (1,) + (-4*m,)*(len(fields(k))-1)
        v = (-1, m) + (-1,)*(len(fields(k))-2)

        def data(w):
            l = -w[2]
            readings = [4*x + 8*m*w[0]+l for x in w[1:]]
            readings += [s*x-4*m*l for x in w for s in (1, -1)]
            f = sum(max(z, 0) for z in readings)
            return readings, 32*m*f - 8*m*l

        for w in (a, v):
            readings, h = data(w)
            assert max(readings) < 0 and h < -max(map(abs, w))
        assert max(v[0], 0)-v[0] == 1
        assert -dot(v, H((1, 0, 0, 0))) == m+1
        # A nonempty tie has alpha >= 0 and some nonnegative ordinary price.
        for alpha, x, y, z in product((0, 1, 5), (-12, 0, 3), (-21, 0, 2), (-8, 1, 7)):
            w = (alpha, x, y, z)
            if max(w[1:]) >= 0:
                assert data(w)[1] > max(map(abs, w))
    print("upper mask: gap 1 vs gains M+1 for M=1,37,2^200")


def flow_test():
    # A 2-d slope table. Two reconvergences and a repeated input.
    # The aggregate gives one direct demand to each physical maximum.
    leaf = ((1, 0), (0, 1), (0, 0))
    gates = [("m", 0, 1), ("+", 3, 3), ("m", 3, 2), ("+", 4, 5),
             ("m", 6, 4), ("m", 5, 7)]
    n = len(leaf) + len(gates)
    weight = [int(op == "m") for op, _, _ in gates]
    initial = [0]*len(leaf)+weight

    def trace(w):
        reference, choices = list(leaf), []
        for op, i, j in gates:
            if op == "m" and dot(w, reference[i]) < dot(w, reference[j]):
                i, j = j, i
            choices.append((op, i, j))
            reference.append(add(reference[i], reference[j]) if op == "+" else reference[i])
        return reference, choices

    count = 0
    for w in ((1, 3), (2, 1), (-2, -3), (-3, -1)):
        ref, branch = trace(w)
        for ratios in product((F(0), F(1, 3), F(1)), repeat=sum(weight)):
            ratios = iter(ratios)
            changes, slopes = [], list(leaf)
            for op, i, j in branch:
                f = next(ratios) if op == "m" else F(0)
                changes.append(f)
                slopes.append(add(scale(1-f, slopes[i]), scale(f, slopes[j])) if op == "m"
                              else add(slopes[i], slopes[j]))
            demand, local = list(initial), []
            for z in reversed(range(len(gates))):
                op, i, j = branch[z]
                incoming = demand[z+len(leaf)]
                if op == "+":
                    demand[i] += incoming
                    demand[j] += incoming
                else:
                    drift = incoming*changes[z]
                    local.append(scale(drift, sub(ref[j], ref[i])))
                    demand[i] += incoming-drift
                    demand[j] += drift
            direct = total(scale(initial[i], sub(slopes[i], ref[i])) for i in range(n))
            assert direct == total(local)
            assert total(scale(demand[i], leaf[i]) for i in range(len(leaf))) == \
                total(scale(initial[i], slopes[i]) for i in range(n))
            count += 1
    print("repeated and reconverging sums:", count, "fractional load checks")


def area(a, b, c):
    u, v = sub(b, a), sub(c, a)
    return u[0]*v[1]-u[1]*v[0]


def hull(points):
    # These fixtures are planar in the basis H(0), H(1).
    def chain(zs):
        out = []
        for x in zs:
            while len(out) >= 2 and area(out[-2], out[-1], x) <= 0:
                out.pop()
            out.append(x)
        return out[:-1]
    return chain(sorted(points)) + chain(sorted(points, reverse=True))


def contains(poly, x):
    return all(area(a, b, x) >= 0 for a, b in zip(poly, poly[1:]+poly[:1]))


def polygon_test():
    # Raw slope shifts making all terms nonnegative do not change displacements.
    apex = (1, 0)
    base = ((0, 0), (1, -1))
    p, q, r, s = (1, 0), (1, -1), (0, 4), (-1, 4)
    z, a, b, c = (0, 0), (1, 2), (2, 1), (2, 2)
    fixtures = [[(p, r), (q, s), (p, q, r, s)],
                [(z, a), (z, a, b), (z, a, b, c)]]
    for j, wires in enumerate(fixtures):
        poly = hull(set(total(t) for t in product(*wires)))
        joint = hull(set(add(x, u) for x in poly for u in base))
        for x in poly:
            low = contains(joint, add(x, apex))
            partners = [u for u in base if add(x, u) in joint]
            assert partners
            steps = [contains(poly, add(sub(x, apex), u)) for u in partners]
            assert all(v != low for v in steps)
        for axis in ((1, 0), (0, 1)):
            values = [dot(x, axis) for x in poly]
            assert values.count(max(values)) == 2
        if j == 0:
            high = add(add(p, p), q)
            assert high in poly and not contains(poly, sub(high, apex))
            assert add(high, base[0]) not in joint
        else:
            assert z in poly and contains(joint, apex)
            assert not any(contains(poly, sub(apex, d)) for d in base)
            assert contains(poly, (F(1, 2), F(1, 2)))
    print("two exact aggregate polygons: coexposure and fractional exceptions")


if __name__ == "__main__":
    low_test()
    high_test()
    flow_test()
    polygon_test()
