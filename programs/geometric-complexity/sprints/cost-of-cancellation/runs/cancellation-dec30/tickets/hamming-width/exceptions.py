"""Check the full projected identity (15) and both directions of (16).

Classify products on the original cube before restriction. Use the same
signed solutions as in mixing.py and integer-scaled projections throughout.
"""

from fractions import Fraction as F
from itertools import product

from mixing import make
from rank import rank


def multiply(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def check(t, p, q, k, theta):
    labels, rows, _ = make(t, p, q, k, theta)
    used, cuts, other = [], [], []
    for tag, f, g, u, v in rows:
        assert set(f) <= {0, 1}
        if not any(f) or not any(g):
            assert not (u and any(u) and v and any(v))
            continue
        mass = max(g)
        if tag != "residual" and any(u) and any(v):
            used.append(f)
        if all(y == mass*(1-x) for x, y in zip(f, g)):
            cuts.append((f, mass))
        else:
            assert tag == "residual"
            other.append((f, g))

    for a, b in product(range(len(labels)), repeat=2):
        diff = [x-y for x, y in zip(labels[a], labels[b])]
        bound = q*rank([diff[i*p:(i+1)*p] for i in range(t)])
        assert bound <= sum(c[a]*(1-c[b]) for c in used)

    m = min(t, p, q)
    for h, w in sorted({(t, p), (m, m)}):
        bits = [i*p+j for i in range(h) for j in range(w)]
        sub = [a for a, x in enumerate(labels) if sum(x) == sum(x[i] for i in bits)]
        size = len(sub)
        assert size == 2**(h*w)
        # P is scaled by size. Its kernel contains the affine input space.
        P = [[size*(a == b)-1-sum(1-2*(labels[a][i] ^ labels[b][i]) for i in bits)
              for b in sub] for a in sub]
        assert multiply(P, P) == [[size*x for x in row] for row in P]
        H = [[sum(f[a]*g[b] for f, g in other) for b in sub] for a in sub]
        PC = multiply(P, [[f[a] for f, _ in cuts] for a in sub])
        weighted = [[x*mass for x, (_, mass) in zip(row, cuts)] for row in PC]
        residual = multiply(multiply(P, H), P)
        assert residual == multiply(weighted, list(zip(*PC)))
        masks = multiply(P, [[c[a] for c in used] for a in sub])
        assert 0 < rank(masks) <= rank(PC) == rank(residual) <= len(other)
        print(f"{t}x{p} q={q} on {h}x{w}, {len(other)} noncuts, "
              f"projected ranks {rank(masks)} used and {rank(residual)} residual")


if __name__ == "__main__":
    check(2, 2, 2, 2, F(9, 10))
    check(2, 3, 2, 3, F(999, 1000))
