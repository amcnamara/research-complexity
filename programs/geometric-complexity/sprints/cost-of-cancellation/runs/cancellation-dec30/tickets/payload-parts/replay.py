"""Exact small structural checks. Run directly from the repository root."""
from fractions import Fraction as F
from itertools import product

ZERO, ONE = F(0), F(1)


def subsets(labels):
    for bits in product((0, 1), repeat=len(labels)):
        yield frozenset(x for x, bit in zip(labels, bits) if bit)


def losses(X, b, r):
    for S, J in product(subsets(range(len(b))), subsets(range(len(r)))):
        yield (S, J), (sum(b[i] for i in S) + sum(r[j] for j in J)
                       - sum(X[i][j] for i in S for j in J))


def tiny():
    # Each half has a single left vertex with receipt 1. The two right
    # payments sum to 1. X is one on both edges and the penalty is 6.
    def ordinary(u):
        r = [u, 1 - u]
        table = dict(losses([[ONE, ONE]], [ONE], r))
        # The zero-selector score is at most 2 before centering.
        return max(-x for x in table.values()), sum(x == 0 for x in table.values())

    def costs(z):
        add = 4 * abs(z - F(1, 2))
        return add, add + ordinary(z)[0] + ordinary(2-z)[0]

    assert ordinary(ONE) == (0, 4)
    assert [costs(z) for z in (F(1, 2), ONE)] == [(0, F(1, 2)), (2, 2)]
    for k in range(-128, 257):
        z = F(k, 64)
        assert ordinary(z)[0] == max(0, z-1, -z)
        assert costs(z)[1] >= F(1, 2)
    print("unrestricted addition 0, positive 1/2, legal 2, local ties 4")


def rank(rows):
    # Row elimination on the differences of concrete visible prices.
    pivots = {}
    for row in rows:
        for col, pivot in sorted(pivots.items()):
            row = [x - row[col]*y for x, y in zip(row, pivot)]
        if any(row):
            col = next(j for j, x in enumerate(row) if x)
            pivots[col] = [x/row[col] for x in row]
    return len(pivots)


def simplex():
    p, q = 4, 2
    edges = list(product(range(p), range(q)))
    internal = [(a, j) for a, j in edges if (a == 0) == (j == 0)]
    unit = F(1, 1024)

    def anchor(weight=None, payment=None, forced=False):
        X = [[ONE + unit*((i, j) == weight) for j in range(q)] for i in range(p)]
        b, r = [ZERO]*p, [ZERO]*q
        half_r = [ZERO]*q
        for a, j in edges:
            w = X[a][j]
            if forced:
                right = (w if a == 0 else ZERO) if a < 2 else unit
            elif (a, j) in internal:
                right = (w/2 if a < 2 else 2*unit) + unit*((a, j) == payment)
            else:
                right = w if a == 0 else ZERO
            assert 0 <= right <= w
            b[a] += w - right
            r[j] += right
            if a < 2:
                half_r[j] += right
        assert b[0] + half_r[0] == X[0][0]
        table = dict(losses(X, b, r))
        assert min(table.values()) == 0
        if forced:
            assert b[:2] == [0, sum(X[1])] and b[0]+r[0] > X[0][0]
        else:
            assert b[0]+r[0] == X[0][0] and sum(v == 0 for v in table.values()) == 3
        return sum(X, []) + b + r[:-1]

    anchors = ([anchor()] + [anchor(weight=e) for e in edges]
               + [anchor(payment=e) for e in internal] + [anchor(forced=True)])
    dim = p*q + p + q-1
    assert len(anchors) == dim + 1
    steps = [[x-y for x, y in zip(z, anchors[0])] for z in anchors[1:]]
    assert rank(steps[:-1]) == dim-1 and rank(steps) == dim
    # The coefficients in Parts.propagate also admit negative affine coordinates.
    coeff = [F(8), F(-7)] + [ZERO]*(dim-1)
    mu = F(1, dim+1)
    theta = mu / (1 + sum(map(abs, coeff)))
    weights = [mu - theta*x for x in coeff]
    assert min(weights) > 0 and sum(weights) + theta == 1
    for col in zip(*anchors):
        probe = sum(a*x for a, x in zip(coeff, col))
        assert theta*probe + sum(a*x for a, x in zip(weights, col)) == mu*sum(col)
    print(f"wall dimension {dim-1}, simplex dimension {dim}, anchors {len(anchors)}")


def mixed():
    q = 8
    d = [F(j+1, q) for j in range(q)]
    delta, rho = F(1, 128), F(1, 32)
    count = 0
    for tilt in ([ZERO]*q, d, [-x for x in d], [(-1)**j*F(j+1) for j in range(q)]):
        good = 0
        for sign in (1, -1):
            gamma = [x+sign*y for x, y in zip(tilt, d)]
            cheap = gamma.index(min(gamma))
            group = {6, 7} if sign == 1 else {0, 1}
            if min(gamma[j] for j in group) - gamma[cheap] < F(1, 2):
                continue
            good += 1
            # One first-side mixed cut. One right label may be in or out.
            for omitted in (group, {min(group)}):
                h = min(omitted, key=lambda j: gamma[j])
                gap = gamma[h] - gamma[cheap]
                X = [[ONE]*q for _ in range(2)]
                X[0][0] -= sign*delta/2
                U2 = ONE + sign*delta/2
                J = set(range(q)) - omitted
                b = [ZERO, ZERO]
                r = [ZERO]*q
                for a, j in product(range(2), range(q)):
                    w = X[a][j]
                    right = w/2 if (a == 0) == (j in J) else w*(a == 0)
                    b[a] += w - right
                    r[j] += right
                table = dict(losses(X, b, r))
                assert min(table.values()) == 0
                assert sum(x == 0 for x in table.values()) == 3
                for nu in (rho/4, rho/2, 3*rho/4):
                    bad = r.copy()
                    bad[h] += nu
                    bad[cheap] -= nu
                    assert b[0] + sum(bad[j]-X[0][j] for j in J) == -nu
                    # All transfers from a cheapest label to an omitted label.
                    K = F(16*4*q)/delta
                    for j in omitted:
                        cost = nu*(gamma[j]-gamma[cheap])
                        assert cost >= nu*gap >= nu/2
                        if j == h:
                            assert cost == nu*gap
                            corrected = bad.copy()
                            corrected[j] -= nu
                            corrected[cheap] += nu
                            assert corrected == r
                    assert (K*(X[0][0]-1) + sum(x*y for x, y in zip(d, bad)))*sign < 0
                    assert (K*(U2-1) + rho*d[cheap])*sign > 0
                    count += 1
        assert good
    print(f"mixed-weight checks {count}")


def embedding():
    # One active selector. Vary a 2 by 2 rectangle in a 4 by 4 half.
    count = 0
    for signs in product((-1, 1), repeat=4):
        X = [[ONE + F(s, 128) for s in signs[j:j+2]] for j in (0, 2)]
        for bits in product((0, 1), repeat=2):
            b = [sum(row)*(1-bit) for bit, row in zip(bits, X)]
            r = [sum(X[i][j]*bits[i] for i in range(2)) for j in range(2)]
            Y = [[ONE]*4 for _ in range(4)]
            Y[2][0] -= F(1, 256)
            B, R = b+[ZERO, ZERO], r+[ZERO, ZERO]
            for i, j in product(range(4), repeat=2):
                if i < 2 and j < 2:
                    Y[i][j] = X[i][j]
                    continue
                # 2 is always in, 3 always out. Prefer paying the outside end.
                to_right = i == 2 or (i < 2 and j == 3)
                if to_right:
                    R[j] += Y[i][j]
                else:
                    B[i] += Y[i][j]
            for (S, J), loss in losses(X, b, r):
                A, T = S | {2}, J | {2}
                assert sum(B[i] for i in A) + sum(R[j] for j in T) - sum(
                    Y[i][j] for i in A for j in T) == loss
                count += 1
    print(f"ordinary cut pullbacks {count}")


if __name__ == "__main__":
    tiny()
    simplex()
    mixed()
    embedding()
