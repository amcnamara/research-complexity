"""Integer replay for the paired endpoint at p = m = 2.

Data are in quarters, prices in 1/128 units. Use the seven-product instance
from payments.py twice with the same binary site matrices.
"""
from functools import cache
from itertools import product

from payments import ATOMS, C, SCALE, S, STATES, dot, flags, payment, rows

BITS = range(2)
PAIRS = tuple(product(BITS, repeat=2))


def lower_and_cap(w, x, y):
    z = tuple(max(0, x[a]+y[b]-w) for a, b in PAIRS)
    cap = min(sum(min(2*i, sum(y)) for i in x), sum(min(2*i, sum(x)) for i in y))
    assert min(z) >= 0 and sum(z) <= cap
    return z, cap


def misses(u, w, x, y):
    mis = tuple(abs((x, y)[s//2][a] - w*(s % 2)) for a, s in enumerate(u))
    d = sum(mis) + w*(u[0]//2 != u[1]//2)
    predicted = tuple((u[a] == 1)*y[b] + (u[b] == 3)*x[a] for a, b in PAIRS)
    return mis, d, predicted


def check_lines():
    checks = 0
    for w in range(5):
        for data in product(range(w+1), repeat=4):
            x, y = data[:2], data[2:]
            z, cap = lower_and_cap(w, x, y)
            for u in product(range(4), repeat=2):
                _, d, pred = misses(u, w, x, y)
                assert cap-sum(z) <= 2*d
                assert all(abs(a-b) <= d for a, b in zip(z, pred, strict=True))
                checks += 1
    return checks


def mixture(weights, X, Y, pos):
    pieces = [lower_and_cap(w, X[2*j:2*j+2], Y[2*j:2*j+2]) for j, w in enumerate(weights)]
    V = list(map(sum, zip(*(z for z, _ in pieces))))
    if pos is not None:
        V[pos] += sum(cap for _, cap in pieces) - sum(V)
    return weights, X, Y, tuple(V)


@cache
def get_column(u, point):
    w, x, y, V = point
    d = 0
    residual = list(V)
    losses = []
    for j in BITS:
        k = 2*j
        mis, dj, pred = misses(u[k:k+2], w[j], x[k:k+2], y[k:k+2])
        losses.extend(mis)
        d += dj
        for i in range(4):
            residual[i] -= pred[i]
    assert max(map(abs, residual)) <= 3*d
    return d, tuple(residual), tuple(losses)


def products(p, u, T, x, y):
    # Split entries in quarters into two inputs in half units, each of
    # magnitude <= 1. Summing the two doubled payments gives quarter units.
    paid = 0
    for side, z, A in ((0, y, T), (1, x, (T[0], T[2], T[1], T[3]))):
        for piece in (tuple(i//2 for i in z), tuple(i-i//2 for i in z)):
            paid += payment(flags(p, side), flags(u, side), A, piece)
    return paid


def check():
    half = (1,)*4
    columns = [mixture((2, 2), half, half, i) for i in range(4)]
    assert columns[0][3] == (8, 0, 0, 0)
    columns.extend([mixture((1, 3), (0, 1, 2, 3), (1, 1, 0, 1), 1),
                    mixture((2, 2), (2, 0, 1, 1), (0, 2, 1, 1), None),
                    mixture((4, 0), (4, 0, 0, 0), (4, 4, 0, 0), 0)])
    count = zeros = 0
    for p, T, _, _ in rows():
        # Mixed directions only, including changes of optimizer and ties.
        F = [[S*(2*(s % 2)-1) if s//2 == side else 0 for s in p] for side in BITS]
        rho = sum(map(abs, T))
        assert 24*rho <= S
        sigma = 3*rho
        bias = [S*(1-sum(i % 2 for i in p[2*j:2*j+2])) for j in BITS]
        supports = []
        for j in BITS:
            k = 2*j
            best = max(2*bias[j] + dot(F[0][k:k+2], x) + dot(F[1][k:k+2], y)
                       + dot(T, V) for x, y, V in ATOMS[:16])
            assert best % 2 == 0
            supports.append(best//2)
        h = max(supports)
        for point in columns:
            w, x, y, V = point
            loss = 4*h - dot(w, bias) - dot(x, F[0]) - dot(y, F[1]) - dot(T, V)
            ell, R, fixloss = get_column(p, point)
            base = (S-sigma)*ell
            for j in BITS:
                k = 2*j
                side = p[k]//2
                bits = [s % 2 for s in p[k:k+2]]
                hinge = [sum(bits[a]*T[2*b+a if side else 2*a+b] for a in BITS) for b in BITS]
                assert supports[j] == S + sum(max(0, v) for v in hinge)
                base += w[j]*(h-supports[j]) + sum(
                    w[j]*max(0, v)-v*(x if side else y)[k+b] for b, v in enumerate(hinge))
            assert base + sigma*ell - dot(T, R) == loss >= 0
            for u in STATES:
                E = [int(a != b) for a, b in zip(p, u)]
                d, M, mis = get_column(u, point)
                bridge = 0
                rest = gap = 0
                for i in range(4):
                    j = i//2
                    step = w[j]*E[i] + fixloss[i] - mis[i]
                    assert step >= 0
                    bridge += step + 2*(4-w[j])*E[i]
                    if i % 2:
                        across = E[i-1]+E[i] - int(u[i-1]//2 != u[i]//2)
                        assert across >= 0
                        bridge += w[j]*across
                    site = SCALE*(S - F[u[i]//2][i]*(2*(u[i] % 2)-1))
                    squares = sum((flags(p,s)[i]-flags(u,s)[i])**2 for s in BITS)
                    unused = site - 2*sigma*E[i] - C*rho*squares
                    assert unused >= 0
                    rest += unused
                    gap += site
                assert bridge == 8*sum(E)+ell-d
                first = sigma*d-dot(T, M)
                assert first >= 0
                paid = base + first + sigma*bridge + products(p, u, T, x, y) + 4*rest
                assert paid == loss + 4*gap
                count += 1
                zeros += paid == 0
    print(f"local={check_lines()} entries={count} zero={zeros} max_mixed=8/4")


if __name__ == "__main__":
    check()
