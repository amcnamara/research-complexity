"""Exact small controls for concentration.md. Only explicit convex toy graphs."""
from fractions import Fraction as Q
from itertools import product, combinations

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def run(rows, out, x):
    s, u = [], []
    for a, b, coeff in rows:
        s.append(dot(a, x)+b+dot(coeff, u))
        u.append(max(0, s[-1]))
    return s, dot(out, u)


def forms(rows, bits):
    ns = []
    for a, b, coeff in rows:
        ns.append(tuple(t+sum(c*n[i]*on for c, n, on in zip(coeff, ns, bits))
                        for i, t in enumerate((*a, b))))
    return ns


def independent(ns):
    return any(a[i]*b[j] != a[j]*b[i] for a, b in combinations(ns, 2)
               for i, j in combinations(range(len(a)), 2))


def constants(rows):
    # Small direct enumeration for the check only. All coefficients integral.
    d, g = len(rows[0][0]), len(rows)
    fs = set(n for mask in product((0, 1), repeat=g) for n in forms(rows, mask))
    B = max(4, max(abs(t) for n in fs for t in n))
    base = B**3
    v, w = [tuple(base**(j*step) for j in range(d)) for step in (1, d)]
    weights = tuple(base**(i*d*d) for i in range(g))
    H = 1+d*B*max(v)
    M = 2*g*max(weights)*(1+d*B*max(w+v))**2
    return v, w, weights, Q(1, 8*H**2), H, M


def clip(b, t):
    return max(-b, min(b, t))


def radius(rows, s, pars, stats):
    v, w, weights, cap, H, M = pars

    def test(r):
        gap = min(max(0, r-abs(t), abs(t)-2*r) for t in s)
        if not gap:
            return 0
        # Large positives pass the derivative. Only small gates are read.
        masks = [M*max(0, t-r) for t in s]
        reads = [M*max(0, 2*r-abs(t)) for t in s]

        def probe(vec):
            uses, observed = [], []
            for (a, _, coeff), mb, rb in zip(rows, masks, reads):
                d = dot(a, vec)+dot(coeff, uses)
                assert abs(d) <= M*r
                uses.append(clip(mb, d))
                observed.append(clip(rb, d))
            return observed

        pv, pw = (dot(weights, probe([r*t for t in vec])) for vec in (v, w))
        Z = sum(map(abs, probe([pv*b-pw*a for a, b in zip(v, w)])))
        frozen = forms(rows, [t > 2*r for t in s])
        ns = [f[:-1] for t, f in zip(s, frozen) if abs(t) < r]
        assert (Z >= r) == independent(ns)
        stats["reject" if Z else "accept"] += 1
        return max(0, min(gap, r-Z))

    return max(test(r) for r in {cap, *(min(cap, abs(t)/3) for t in s)}) / Q(2*H)


def audit(rows, out, box):
    pars = constants(rows)
    v = pars[0]
    stats = dict(inputs=0, accept=0, reject=0, walls=0, repeated=0, distinct=0)
    # Include prices tiny enough to exercise the guards inside the cap.
    for scale in [Q(1), pars[3]/8]:
        for point in product(box, repeat=len(v)):
            x = tuple(scale*i for i in point)
            s, value = run(rows, out, x)
            delta = radius(rows, s, pars, stats)
            stats["inputs"] += 1
            samples = {j: run(rows, out, [a+j*delta*b for a, b in zip(x, v)])
                       for j in (-2, -1, 1, 2)}
            assert max(2*samples[j][1]-samples[2*j][1] for j in (-1, 1)) == value
            # Determine the actual two gradients along the probe independently.
            def slope(side):
                u = []
                for t, (a, _, c) in zip(s, rows):
                    d = dot(a, v)+dot(c, u)
                    u.append(d if t > 0 or (t == 0 and side*d > 0) else 0)
                return dot(out, u)

            if slope(1) == slope(-1):
                continue
            frozen = forms(rows, [t > 0 for t in s])
            tied = [n[:-1] for n, t in zip(frozen, s) if not t]
            if independent(tied):
                continue
            assert delta > 0
            stats["walls"] += 1
            stats["repeated"] += s.count(0) > 1
            for j in (-1, 1):
                assert samples[j][1] == value+j*delta*slope(j)
                assert samples[2*j][1] == value+2*j*delta*slope(j)
                assert 2*samples[j][1]-samples[2*j][1] == value
            # The radius remains positive on this small crossing. Each side's
            # extrapolation recovers its affine continuation even on the loser.
            eps = delta/1000
            for side in (-1, 1):
                p = tuple(a+side*eps*b for a, b in zip(x, v))
                shift = radius(rows, run(rows, out, p)[0], pars, stats)
                assert shift > eps
                def f(k):
                    return run(rows, out, [a+k*shift*b for a, b in zip(p, v)])[1]
                for j in (-1, 1):
                    assert 2*f(j)-f(2*j) == value+side*eps*slope(j)
                stats["distinct"] += 1
    assert stats["walls"] and stats["reject"]
    return stats


if __name__ == "__main__":
    # max(x,y,0) with two x gates, a flat comparison and offset parallel planes.
    graph = [((1, 0), 0, ()), ((0, 1), 0, (-1,)), ((1, 0), 0, ()),
             ((0, 0), 0, (-1, 0, 1)), ((1, 0), -1, ()), ((-1, 0), -1, ())]
    print("simplex", audit(graph, [0, 1, 1, 1, 0, 0], range(-2, 3)))
    # Four-slot image, with one additional duplicate and one open half-space tie.
    graph = [((1, 0, 0, 0), 0, ()), ((0, 1, 0, 0), 0, ()),
             ((0, 0, 1, 0), 0, (-1, -1)), ((0, 0, 0, 1), 0, (-1, -1, -1)),
             ((1, 0, 0, 0), 0, ()), ((1, 0, 0, 0), 0, (-1,))]
    print("four slots", audit(graph, [1, 2, 2, 1, 1, 0], range(-1, 2)))
