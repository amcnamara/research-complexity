"""Exact replay of a centered slack split. Only local finite controls."""
from fractions import Fraction as F
from itertools import combinations, product


def check(d, m, scale, positive):
    cells = [(x, None) for r in range(3) for x in combinations(range(d), r)]
    cells += [(x, j) for r in range(2) for x in combinations(range(d), r) for j in range(m)]
    n = len(cells)
    h = [F(1, 2) if i == 0 else F(1) for i in range(d)]
    def signal(i, j):
        return int(j == 0) if positive else h[i]

    phi = {(x, j): signal(x[0], j) if len(x) == 1 and j is not None else 0
           for x, j in cells}
    avg_phi = sum(phi.values(), F(0))/n

    def delta(z, i, j):
        return z[(i,), j] - z[(i,), None] - z[(), j] + z[(), None]

    checked = 0
    for pivot in cells:
        z = {c: F(c == pivot) for c in cells}
        avg = sum(z.values())/n
        # step weighting is scaled out, so the ratio of reserve to signal is scale
        for sign in (-1, 1):
            base = {c: (scale*avg + z[c])/2 for c in cells}
            split = {c: base[c]+sign*scale*avg*(phi[c]-avg_phi)/4 for c in cells}
            assert min(split.values()) >= 0
            assert sum(split.values()) == sum(base.values())
            total = 0
            row_errors = [0]*d
            for j in range(m):
                err, norm = 0, 0
                for i in range(d):
                    a = delta(split, i, j)
                    b = delta(z, i, j)/2
                    assert a == b + sign*scale*avg*signal(i, j)/4
                    err += b*b
                    norm += a*a
                    if j:
                        row_errors[i] += a*a
                total += norm
                if not positive:
                    assert err * scale**2 <= 64*n*n * norm
                    checked += 1
            if positive:
                assert max(row_errors)*scale**2 <= 64*n*n * total
                checked += d
    return checked


def distance(d):
    # Best possible uniform error in fitting c*h to a nonzero ternary word.
    h = [F(1, 2)] + [F(1)]*(d-1)
    vals = []
    for w in product((-1, 0, 1), repeat=d):
        if any(w):
            # Intervals for c intersect iff they intersect pairwise.
            vals.append(max((a*k - b*j)/(j+k) for a, j in zip(w, h) for b, k in zip(w, h)))
    assert min(vals) == F(1, 3)
    return len(vals)


if __name__ == "__main__":
    for side in (True, False):
        print("positive slices" if side else "negative columns",
              sum(check(d, d+1, 10**7, side) for d in (2, 3, 4, 5)))
    print("ternary differences", distance(6))
