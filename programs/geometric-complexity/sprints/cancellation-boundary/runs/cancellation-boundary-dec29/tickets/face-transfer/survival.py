"""Check FACE's simultaneous addition on small exposed restrictions.

Use the polygon and unit-error probe from CANCEL, deep-summand/depth.md.
No reconstruction of its lift or support network is needed.
"""

from itertools import product

from paths import coordinates, extend, face
from projected import basis, dot, normal, vec


def diff(x, y):
    return tuple(a-b for a, b in zip(x, y))


def experiment(n, mixed=False):
    # The final retained bits are 0,1,2 in all these experiments.
    inputs = list(product((0, 1), repeat=n))
    if mixed:
        f = face(n)
        keys = list(coordinates(f))
        singles = [keys.index(k) for k in f["projection"][:n]]
        expose = tuple(f["normal"].get(k, 0) for k in keys)
        rows = {}
        for x in inputs:
            ones = extend(f, x)
            rows[x] = tuple(int(k in ones) for k in keys)
            assert dot(expose, rows[x]) == f["value"]
    else:
        rows = {x: vec(x) for x in inputs}
        singles = list(range(n))
    dim = len(next(iter(rows.values())))
    a, b, c = singles[:3]
    words = list(product((0, 1), repeat=n-3))
    zero, b0, c0, a0 = (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0)
    factors = {}
    M = 8
    for triple in product(words, repeat=3):
        x, y, z = (rows[head+tail] for head, tail in zip((zero, b0, c0), triple))
        on_b, on_c = diff(y, x), diff(z, x)
        assert on_b[a] == on_c[a] == 0
        factors[triple] = [tuple(i*u+i*i*v for u, v in zip(on_b, on_c))
                           for i in range(M+1)]
    assert len(factors) == 2**(3*(n-3))
    count = triples = probes = 0

    def verify(scores, winners):
        nonlocal count, triples, probes
        tags = {head: [tail for tail in words if head+tail in winners]
                for head in product((0, 1), repeat=3)}
        if any(not v for v in tags.values()):
            return
        count += 1
        # All chains use the same pyramid. Apply each score to the actual
        # remaining factors. The box is a product of signed intervals.
        keep = dict(factors)
        box = [[-2, 2] if i != a else [0] for i in range(dim)]
        apex = True
        for w in scores:
            if not any(w):
                continue
            if apex:
                for r, r0 in product(tags[a0], tags[zero]):
                    d = diff(rows[a0+r], rows[zero+r0])
                    assert d[a] == 1 and dot(w, d) == 0
                assert 2*sum(abs(v) for i, v in enumerate(w) if i != a) > w[a]
                apex = False
            for i, v in enumerate(w):
                if v:
                    box[i] = [max(box[i], key=lambda t: t*v)]
            for key, points in keep.items():
                heights = [dot(w, z) for z in points]
                top = max(heights)
                keep[key] = [z for z, h in zip(points, heights) if h == top]
        for key in product(tags[zero], tags[b0], tags[c0]):
            assert keep[key] == factors[key]
            triples += 1
        curve = []
        for j in range(M+1):
            # (6j, -3) on b,c. The apex, if present, has value zero.
            val = max(6*j*t for t in box[b]) + max(-3*t for t in box[c])
            val += sum(max(6*j*z[b]-3*z[c] for z in fct) for fct in keep.values())
            assert not apex or val > 0
            curve.append(val)
        for i in range(1, M):
            assert curve[i-1]+curve[i+1]-2*curve[i] >= 6
            probes += 1

    def chain(scores):
        survivors = set(inputs)
        for w in scores:
            top = max(dot(w, rows[x]) for x in survivors)
            survivors = {x for x in survivors if dot(w, rows[x]) == top}
        verify(scores, survivors)

    if mixed:
        for w in product((-1, 0, 1), repeat=n-3):
            chain([expose, tuple(sum(v*(i == s) for v, s in zip(w, singles[3:]))
                                  for i in range(dim))])
    elif n == 4:
        # Every ternary score on ten correlation coordinates. Reject missing
        # retained vertices before evaluating the simultaneous addition.
        for w in product((-1, 0, 1), repeat=dim):
            chain([w])
        assert count > 1
    else:
        # First tie the fifth bit to the fourth, project away the fifth,
        # then choose the fourth bit freely or force it to copy one of three.
        def equality(i, j):
            pairs = [(r, t) for r in range(n) for t in range(r+1, n)]
            return tuple(-int(r in (i, j)) for r in range(n)) + tuple(
                2*int((r, t) == (i, j)) for r, t in pairs)
        for last in [basis(dim, 3), (0,)*dim] + [equality(i, 3) for i in range(3)]:
            chain([equality(3, 4), last])
        for w in product((0, 1), repeat=3):
            chain([normal(w, 2)])
        assert count == 13
    print(f"{n} bits, mixed={mixed}, {count} chains, {triples} surviving triples, "
          f"{probes} second differences")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    experiment(4)
    experiment(5)
    experiment(4, mixed=True)
