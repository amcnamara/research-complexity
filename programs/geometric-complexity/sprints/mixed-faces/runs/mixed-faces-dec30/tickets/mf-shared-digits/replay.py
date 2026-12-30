"""Exact checks for collision.md and sharing.md. Python standard library only."""

from fractions import Fraction
from itertools import product


# k=r=2. A digit of an address is one bit, indexed by (label, pattern).
K = R = 2
PATTERNS = list(product(range(2), repeat=K))
N = len(PATTERNS)
M = P = K ** (R * N)
SCALE = 24
MASSES = (8, 16) + (0,) * (P - 2)
PAYLOAD = [(int(j == 0), int(j == 1), *u) for j in range(R) for u in PATTERNS]


def digit(word, index):
    return (word >> index) & 1


def averaged_copy(transposed, c):
    """Barycenter of the actual atomic residuals and scalars.

    Each pair is (pattern mass, opposite single multiplied by that mass),
    in units of 1/24. Constant opposite means suffice at every position.
    The first active selector fixes X=0. The second fixes Y=1.
    """
    if transposed:
        data = [(2, 0)] * N + [(0, 0)] * (N - 1) + [(16, 8)]
        target = (0, 8, 8, 8)
    else:
        data = [(8, 4)] + [(0, 0)] * (N - 1) + [(4, 4)] * N
        target = (4, 16, 8, 8)
    assert sum(mass for mass, _ in data[:N]) == MASSES[0]
    assert sum(mass for mass, _ in data[N:]) == MASSES[1]
    # Each scaled marginal mean must agree with the other orientation.
    expected = (4, 16) if transposed else (0, 8)
    for j in range(R):
        for a in range(K):
            assert sum(data[j*N+i][0] * u[a] for i, u in enumerate(PATTERNS)) == expected[j]

    bounds, scalars = [], []
    for z in range(M):
        live = [i for i in range(R*N) if digit(z, i) == c]
        bound = (R*N + 1) * sum(data[i][0] for i in live)
        scalar = sum(data[i][1] for i in live)  # only h=1-c is used
        assert -bound <= scalar <= bound
        bounds.append(bound)
        scalars.append(scalar)

    # Scatter changes of digit to the output columns. Later verify by gathering.
    scatter = [[0] * (R + K) for _ in range(M)]
    for z, t in enumerate(scalars):
        for i, payload in enumerate(PAYLOAD):
            if digit(z, i) == c:
                w = z ^ (1 << i)
                for a, coeff in enumerate(payload):
                    scatter[w][a] += coeff * t
    residuals = []
    for w in range(M):
        a = [value - z for value, z in zip(target, scatter[w])]
        assert all(-bounds[w] <= x <= bounds[w] for x in a)
        assert all((abs(x) < bounds[w]) == (bounds[w] > 0)
                   for x in [*a, scalars[w]])
        residuals.append(a)
    return target, bounds, scalars, residuals


COPIES = {(tr, c): averaged_copy(tr, c) for tr in (False, True) for c in range(2)}


def address(position, block, tr, permuted):
    if not permuted:
        return position
    # Each odd multiplier gives a bijection modulo the power of two M.
    return ((2*block + 3 + 2*tr)*position + 7*block + 13*tr) % M


def entry_copies(a, b, permuted):
    for tr in (False, True):
        block, offset = divmod(b if tr else a, K)
        w = address(a if tr else b, block, tr, permuted)
        for c in range(2):
            yield COPIES[tr, c], w, R + offset


def check_matrix(delta, permuted):
    """Check every pooled equation and both signs, including all leading rows."""
    variables = 0
    for (tr, c), (target, bounds, scalars, residuals) in COPIES.items():
        for block in range(M // K):
            columns = [address(i, block, tr, permuted) for i in range(M)]
            assert sorted(columns) == list(range(M))
            for pos, w in enumerate(columns):
                assert -bounds[w] <= scalars[w] <= bounds[w]
                variables += 1
                # Gather contributions independently from the changed columns.
                terms = [(PAYLOAD[i], scalars[w ^ (1 << i)])
                         for i in range(R*N) if digit(w, i) != c]
                for a in range(R + K):
                    change = 0
                    if a >= R:
                        j = K*block + a - R
                        change = delta[pos][j] if tr else delta[j][pos]
                    residual = residuals[w][a] + change
                    assert -bounds[w] <= residual <= bounds[w]
                    assert residual + sum(v[a] * t for v, t in terms) == target[a] + change
                    variables += 1
    assert 2 * variables == (2*M//K) * 2 * M * 2 * (R+2*K-1)


def run_collision():
    assert sum(MASSES) == SCALE and all(mass == 0 for mass in MASSES[2:])
    # Guard mass zero. The first selector has X=0, the second Y=1.
    # Other prescriptions are arbitrary since their masses vanish.
    assert SCALE - sum(MASSES) + M * (0 + MASSES[1] - 16) == 0
    correct = MASSES[1] // 2
    assert correct == 8
    delta = [[0] * M for _ in range(M)]
    pos = ((1 << N) - 1) << N
    assert [digit(pos, i) for i in range(R*N)] == [0]*N + [1]*N
    delta[pos][pos] = 2
    check_matrix(delta, False)
    assert Fraction(correct + delta[pos][pos], SCALE) == Fraction(5, 12)
    print(f"diagonal position {pos}, zero-based: 1/3 -> 5/12, third selector zero")

    for permuted in (False, True):
        moved = 0
        for a in range(M):
            for b in range(M):
                margin = min(data[1][z] - abs(data[3][z][row])
                             for data, z, row in entry_copies(a, b, permuted))
                if margin:
                    assert margin >= SCALE // (6*N)
                    moved += 1
                delta[a][b] = (1 if (a+b) % 2 else -1) if margin else 0
        check_matrix(delta, permuted)
        rho = Fraction(K-1, K)**N
        assert moved >= M*M*(1-4*rho)
        print(f"permuted={permuted}: {moved} independent entries of {M*M}")

    # Every inactive group admits exactly the same all-zero assignment.
    display = P + 2*M + P*(P-1)//2 + 2*P*M + M*M
    overhead = P + 1 + 2*display + 2*P*M + 1
    tables = 2*P*M*N//K
    arrays = (P//R) * (2*M//K) * 2 * M * 2 * (R+2*K-1)
    print(f"inequalities: {overhead} guard and masses, {tables} table, {arrays} array")


def inactive_inside_group():
    # k=2, r=4, p=m=65536. Two labels have zero weight inside the
    # addressed group. All other blocks are supplied by the atomic mixture.
    r = 4
    m = K**(r*N)
    address_bits = (0,)*N + (1,)*N + (0, 1, 0, 1) + (1, 0, 0, 1)
    w = sum(h << i for i, h in enumerate(address_bits))
    assert 0 <= w < m and m % r == 0 and MASSES[2:4] == (0, 0)
    payload = [tuple(int(l == j) for l in range(r)) + u
               for j in range(r) for u in PATTERNS]
    negative_inactive = 0
    for tr in (False, True):
        if tr:
            data = [(2, 0)]*N + [(0, 0)]*(N-1) + [(16, 8)]
            target = (0, 8, 0, 0, 8, 8)
        else:
            data = [(8, 4)] + [(0, 0)]*(N-1) + [(4, 4)]*N
            target = (4, 16, 0, 0, 8, 8)
        data.extend([(0, 0)] * (2*N))
        for c in range(K):
            bound = (r*N + 1) * sum(d[0] for i, d in enumerate(data) if digit(w, i) == c)
            predicted = [0] * (r + K)
            for i, v in enumerate(payload):
                if digit(w, i) == c:
                    continue
                z = w ^ (1 << i)
                live = [d for j, d in enumerate(data) if digit(z, j) == c]
                scalar = sum(d[1] for d in live)
                assert abs(scalar) <= (r*N + 1) * sum(d[0] for d in live)
                for a, entry in enumerate(v):
                    predicted[a] += entry * scalar
            residual = [v - t for v, t in zip(target, predicted)]
            assert all(abs(a) < bound for a in residual)
            negative_inactive += sum(a < 0 for a in residual[2:4])
            residual[r + w % K] += 2
            assert all(abs(a) <= bound for a in residual)
            for a, value in enumerate(residual):
                assert value + predicted[a] == target[a] + 2 * (a == r + w % K)
    assert negative_inactive > 0
    print(f"r=4: {negative_inactive} negative residuals cancel into zero selector rows")


def other_checks():
    for h in range(101):
        assert h * Fraction(3, 4)**h <= Fraction(81, 64)
        assert (h * Fraction(3, 4)**h == Fraction(81, 64)) == (h in (3, 4))
    # One occurrence affine in each direction separately can be missed often.
    for m in range(2, 7):
        words = range(2**m)
        for q, side in product(words, range(2)):
            hits = 0
            for a, d, transpose in product(words, range(2), range(2)):
                # F = 1[x=a]1[y_1=d] or the transpose.
                hits += (q == a) if side == transpose else (q % 2 == d)
            assert Fraction(hits, 4*len(words)) == Fraction(1, 4) + Fraction(1, 2**(m+1))
    print("incidence maximum through 100 labels, both test directions through six bits")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required. Run without -O.")
    run_collision()
    inactive_inside_group()
    other_checks()
