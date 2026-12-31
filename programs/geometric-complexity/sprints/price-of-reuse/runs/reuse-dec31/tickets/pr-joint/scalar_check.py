"""Finite replay of the scalar relaxation at every matching endpoint."""
from fractions import Fraction as Q
from itertools import product, combinations, permutations


def bit(x, i):
    return (x >> i) & 1


def run():
    d, m, H = 3, 3, 11
    z = d-1
    C = H*m + 1  # twice the shift
    masks, steps = range(1 << d), range(m)

    def column(i, sign, j, x, y):
        drift = H * bit(x, z) * sum(1-2*bit(y, p) for p in steps)
        if j == m:
            return C - drift
        return C + sign*bit(x, i)*(1-2*bit(y, j)) + drift

    count = 0
    for order, j in product(permutations(steps), steps):
        w = [3**(j-order.index(k)) if order.index(k) <= j else 0 for k in steps]
        for i, sign, x, y in product(range(z), (-1, 1), masks, range(1 << m)):
            Y = [column(i, sign, k, x, y) for k in range(m+1)]
            assert min(Y) >= 0
            total = sum(a*b for a, b in zip(w+[sum(w)], Y))
            wanted = sum(w[k]*sign*bit(x, i)*(1-2*bit(y, k)) for k in steps)
            assert total == 2*C*sum(w) + wanted
            count += 1
    print("Signed corrections with paid reserve:", count)

    readings = available = 0
    for A, V in product(masks, repeat=2):
        changed = [i for i in range(z) if bit(A ^ V, i)]
        D = {}
        for i in changed:
            sign = bit(A, i)-bit(V, i)
            for j in range(m+1):
                def val(x, y):
                    return column(i, sign, j, x, y)

                for p in steps:
                    dcol = [val(1 << r, 1 << p)-val(1 << r, 0) -
                            val(0, 1 << p)+val(0, 0) for r in range(d)]
                    assert dcol[z] == (2*H if j == m else -2*H)
                    assert dcol[i] == (-2*sign if j == p else 0)
                    D[i, j, p] = dcol
                    readings += 1
        for i in changed:
            for p in steps:
                assert [k for k in D if k[2] == p and D[k][i]] == [(i, p, p)]
        slots = list(product(changed, range(m+1)))
        for size in (0, 1):
            for E in combinations(slots, size):
                for i in changed:
                    # Remaining columns must still give the i direction.
                    # Use one signal column, then cancel its z component
                    # with the return or an off-diagonal signal reading.
                    j = next(j for j in steps if (i, j) not in E)
                    q = (j+1) % m
                    out = [a-b for a, b in zip(D[i, j, q], D[i, j, j])]
                    assert out == [2*(bit(A, i)-bit(V, i))*(r == i) for r in range(d)]
                    available += 1
    print("Mixed vectors:", readings, "scalar reconstructions:", available)


def distance():
    """Test arbitrary translation means and the threshold argument."""
    checked = 0
    for d in range(1, 5):
        for v, b in product(product((0, 1), repeat=d), product((0, Q(1, 2), 1), repeat=d)):
            w = [i-j for i, j in zip(v, b)]
            boundaries = sorted({(Q(1, 2)-s)/t for s, t in zip(v, w) if t})
            candidates = list(boundaries)
            if boundaries:
                candidates.extend([boundaries[0]-1, boundaries[-1]+1])
                candidates.extend((s+t)/2 for s, t in zip(boundaries, boundaries[1:]))
            else:
                candidates.append(0)
            patterns = {tuple(int(s+x*t >= Q(1, 2)) for s, t in zip(v, w))
                        for x in candidates}
            assert len(patterns) <= 2*d+1
            for a in product((0, 1), repeat=d):
                y = [k-j for k, j in zip(a, v)]
                u = sum(k*j for k, j in zip(y, w))
                v2 = sum(k*k for k in w)
                error = sum(k*k for k in y) - (Q(u)/v2*u if v2 else 0)
                assert 4*error >= min(sum(i != j for i, j in zip(a, p)) for p in patterns)
                checked += 1
    print("Line approximation tests:", checked)


def centered():
    d, m = 3, 3
    words = [(x, 0) for x in range(1 << d) if x.bit_count() <= 2]
    words += [(x, 1 << j) for j in range(m)
              for x in range(1 << d) if x.bit_count() <= 1]
    n = len(words)
    f = {(x, y): Q(1, 2) if x == 1 and y else int(bool(x and y)) for x, y in words}
    mean = Q(sum(f.values()), n)
    checked = 0
    for r, rho in product([None, *words], [4*n, 10**5]):
        slack = {w: int(w == r) for w in words}
        bar = Q(sum(slack.values()), n)
        base = {w: (rho*bar+slack[w])/(2*(rho+1)) for w in words}
        t = rho*bar/(4*(rho+1))
        for sign in (1, -1):
            z = {w: base[w] + sign*t*(f[w]-mean) for w in words}
            assert min(z.values()) >= 0 and sum(z.values()) == sum(base.values())
            for i, j in product(range(d), range(m)):
                x, y = 1 << i, 1 << j
                mixed = z[x, y]-z[x, 0]-z[0, y]+z[0, 0]
                assert abs(mixed-sign*t*f[x, y]) <= 2*n*t/rho
                if i > 0:
                    assert abs(mixed) >= t/2
                checked += 1
    print("Centered mixed entries:", checked)


if __name__ == "__main__":
    run()
    distance()
    centered()
