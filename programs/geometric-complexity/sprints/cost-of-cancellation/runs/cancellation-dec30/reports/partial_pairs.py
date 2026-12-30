"""Exact small examples of the partial signed Hamming comparison."""
from itertools import product
from math import gcd


def states(a, labels):
    out = [0]
    for bit, label in zip(a, labels, strict=True):
        out.append(out[-1] ^ (label * bit))
    return out


def check(t, p, q, labels, rank=False):
    n = t*p
    tags = 2*(1 << (max(labels).bit_length()-1))
    assert all(tags//2 <= h < tags for h in labels)
    words = list(product((0, 1), repeat=n))
    xs = list(product((-1, 1), repeat=p*q))
    ys = list(product((-1, 1), repeat=t*q))
    cost = 2*n*q
    st = {a: states(a, labels) for a in words}
    # All local products of the state-change correction, conditioning on
    # the row's old state and bit. Check positivity even on unreachable states.
    for label in set(labels):
        for u, v, i, j in product(range(tags), range(tags), (0, 1), (0, 1)):
            assert (u != v)+(i != j) >= ((u ^ (i*label)) != (v ^ (j*label)))

    def row(a, x):
        ax = [sum(a[i*p+l]*x[l*q+j] for l in range(p))
              for i in range(t) for j in range(q)]
        return [(p, z) for z in ax] + [(1, z) for z in x]

    def col(b, y):
        by = [-sum(b[i*p+l]*y[i*q+j] for i in range(t))
              for l in range(p) for j in range(q)]
        return [(1, z) for z in y] + [(t, z) for z in by]

    rows = {(a, x): row(a, x) for a in words for x in xs}
    cols = {(b, y): col(b, y) for b in words for y in ys}
    pivots = {}
    count = omitted = odd = 0
    for (a, x), rs in rows.items():
        vector = []
        for (b, y), cs in cols.items():
            d = sum(i != j for i, j in zip(a, b))
            signed = sum((a[i*p+l]-b[i*p+l])*x[l*q+j]*y[i*q+j]
                         for i, l, j in product(range(t), range(p), range(q)))
            gap = st[a][-1] != st[b][-1]
            assert gap or d % 2 == 0
            delta = sum((st[a][k] != st[b][k]) + (a[k] != b[k])
                        - (st[a][k+1] != st[b][k+1]) for k in range(n))
            assert delta == d-gap
            # Twice the table scaled by 1/rho, including both signs per term.
            pay = 2*cost*delta
            if gap:
                for (u, f), (v, g) in zip(rs, cs, strict=True):
                    assert u >= abs(f) and v >= abs(g)
                    pay += (u+f)*(v+g)+(u-f)*(v-g)
            assert pay == 2*(cost*d+gap*signed)
            count += 1
            odd += d % 2
            omitted += (not gap and signed != 0)
            if rank:
                vector.append(pay)
        if rank:
            # Fraction-free elimination for this finite numerical check.
            for i in range(len(vector)):
                if not vector[i]:
                    continue
                if i not in pivots:
                    pivots[i] = vector
                    break
                basis = pivots[i]
                g = gcd(vector[i], basis[i])
                s, r = basis[i]//g, vector[i]//g
                vector = [s*u-r*v for u, v in zip(vector, basis)]
    assert odd == count//2 and omitted > 0
    if rank:
        assert len(pivots) == 1+n+tags*q*(t+p)
    print((t, p, q), "entries", count, "odd", odd, "changed", omitted,
          "rank", len(pivots) if rank else "untested")


def copy_test():
    # First row is the free instance. The two copies use different rows.
    labels = (2, 3, 2, 2, 3, 3)
    count = 0
    for a, b, x, y in product(product((0, 1), repeat=2),
                              product((0, 1), repeat=2),
                              product((-1, 1), repeat=4),
                              product((-1, 1), repeat=2)):
        def embed(z):
            return z + (z[0], 0, 0, z[1])
        u, v = embed(a), embed(b)
        assert states(u, labels)[-1] == states(v, labels)[-1] == 0
        d = sum(i != j for i, j in zip(a, b))
        assert sum(i != j for i, j in zip(u, v)) == 2*d
        def slope(z, w, y0):
            return sum((z[2*i+l]-w[2*i+l])*x[2*l+j]*y0[2*i+j]
                       for i, l, j in product(range(len(z)//2), range(2), range(2)))
        assert sum(slope(u, v, y+(s,)*4) for s in (-1, 1)) == 2*slope(a, b, y)
        count += 1
    print("subinstance tests", count)


if __name__ == "__main__":
    check(2, 2, 2, (2, 3, 3, 2))
    check(3, 2, 1, (2, 3, 2, 2, 3, 3), rank=True)
    copy_test()
