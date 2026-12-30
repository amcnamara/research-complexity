"""Exact checks of fixed restrictions, cost inequalities and star menus."""

from fractions import Fraction as F
from itertools import product


def rank(rows):
    pivots = {}
    for row in rows:
        x = list(map(F, row))
        for i in range(len(x)):
            if not x[i]:
                continue
            if i not in pivots:
                pivots[i] = [a / x[i] for a in x]
                break
            x = [a - x[i] * b for a, b in zip(x, pivots[i])]
    return len(pivots)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def add(a, b, coeff=1):
    return tuple(x + coeff * y for x, y in zip(a, b, strict=True))


def mul(c, a):
    return tuple(c * x for x in a)


def readings(rho, eta):
    # Symbols 0,1 are the old reading and a later shared maximum.
    # The remaining 36 entries are the 6 triples of singles and pairs.
    def row(i):
        return tuple(int(j == i) for j in range(38))

    t, g = row(0), row(1)
    first, second, third = [t], [g, add(g, t)], []
    for i in range(6):
        a, b, d, c, e, f = [row(2 + 6 * j + i) for j in range(6)]
        second.extend((add(d, b, -1), add(e, add(a, b), -rho),
                       add(f, add(b, c), -rho)))
        third.extend((add(b, a, -eta), add(c, a, 2)))
    third += [add(t, second[-1]), add(g, third[0]), third[1]]
    assert [rank(rows) for rows in (first, first + second, first + second + third)] == [1, 20, 32]
    # After fixing t, the realized g is constant. Padded formal charge
    # can strictly exceed the new slope rank.
    assert rank([r[2:] for r in second]) == 18
    # Projecting the second kernel to A, B or E has rank 12 each,
    # but no nonzero solution can move just one parent.
    for i in range(3):
        assert rank([r[2 + 12*i:14 + 12*i] for r in second]) == 12
    return first + second + third


def selectors(root, child, reward):
    # With zero data bits, check every flag choice. A free data triple
    # must pay no penalty, every other triple loses >= child per set bit.
    accepted = set()
    for flags in product((0, 1), repeat=9):
        f, h = flags[:3], flags[3:]
        s = sum(f)
        score = root * (2*s - s*s) - root * sum(
            (1 - f[i//2])*bit for i, bit in enumerate(h))
        a = sum(h[:2])
        score += child * (2*a - a*a + h[3] - h[2])
        loss = [root * (1 - f[i//2]) for i in range(6)]
        for i in (0, 1, 3):
            loss[i] += child * (1 - h[i])
        loss[2] += child
        if score == root + child:
            (j,) = [i for i, penalty in enumerate(loss) if not penalty]
            assert sum(h) == 1 and h[j] and f[j//2] and s == 1
            assert all(penalty >= child for i, penalty in enumerate(loss) if i != j)
            accepted.add(j)
        else:
            assert score + 36 * (reward + 8) < root + child - 6
    assert accepted == {0, 1, 3}


def three_reads():
    # A fixed three-level face: one root selects one of A, B, E.
    # A can select either triple, B only the second and E neither.
    huge = 2**240 + 1
    root, child, reward = 10**6, 10**4, 100
    assert root > 2 * child + 36 * (reward + 8)
    assert child > 2 * 36 * (reward + 8)
    selectors(root, child, reward)
    words = [(i, j, k, i*j, i*k, j*k) for i, j, k in product((0, 1), repeat=3)]
    paths = tests = coupled = 0
    for t in (-1, -huge):
        g = max(0, t + huge + 1, t + huge + 1)
        rho = F(-1, t)
        eta = F(huge) if g == 1 else F(1, huge)
        checks = readings(rho, eta)
        chosen = int(eta > 1)
        normalizer = 1 / max(F(1), eta)
        transcript = None
        paths += 1
        for x, y, z in product(range(-2, 3), repeat=3):
            v = (0, x, y, 0, 0, z)
            a = mul(normalizer, v)
            b, c = mul(eta, a), mul(-2, a)
            center = (reward, 0, 0, 0, 0, 0)
            if chosen:
                b = add(b, center)
            else:
                a = add(a, center)
            data = a, b, b, c, mul(rho, add(a, b)), mul(rho, add(b, c))
            signal = (t, g) + sum(data, ())
            answers = tuple(dot(r, signal) for r in checks)
            if transcript is None:
                transcript = answers
            assert answers == transcript
            assert all(abs(s) <= reward + 8 for s in signal[2:])
            # Every word of the selected face has its advertised score.
            # Block B's first triple is pinned off even when it copies b.
            for j, price in enumerate(data):
                for w in words:
                    value = dot(price, w)
                    if j == chosen and w[0]:
                        assert value == reward + x*w[1] + y*w[2] + z*w[5]
                    elif j in (0, 1, 3):
                        assert value <= 12 < reward - 6
                    elif value >= reward:
                        coupled += 1
                    tests += 1
    assert coupled > 0
    return paths, tests, coupled


def D(n):
    return n*(n+1)//2


def ceil_log(n):
    return (n-1).bit_length()


def M(t):
    return 256*t*ceil_log(8*t)


def parameters():
    # Use exact floors, including at the last step, and a nonzero depth.
    for p in (2, 3, 4, 8, 16, 32):
        n = 2**(128*p)
        delta = F(1, 8)
        tau = delta / (2**20 * p)
        X = ceil_log(8*n) / tau
        assert X.denominator == 1
        X = int(X)
        Y = F(n, (4*X*X)**(p-1))
        B = n**3
        depth = 1 << (8*p)
        L = depth * ceil_log(1 + n*B)
        assert Y >= 64*X*X/tau and L <= Y/(8*X)
        s = n
        total = F(0)
        for i in range(p):
            N = s - L
            if i < p-1:
                r = 1 << ((N//X).bit_length()-1)
                t = N//(X*X)
                J = (D(N) + D(t) - 1)//D(t)
                u = 6*ceil_log(r)*r + J
                assert N-u >= r >= 2
                A = N*(u+1) + ((1+64*M(t))*N*N + r-1)//r
            else:
                t = N//X
                A = 2*N + 16*(N-1)*M(t)
            cost = F(D(s)-D(N)+A, D(s))
            assert 0 < cost < 2**17*tau
            total += cost
            if p == 3 and i == 1:
                assert (delta-total)*D(n)/D(t) >= delta*X**4/4
            s = t
        assert total < delta/8
        assert s - L >= Y/(8*X) > 8*ceil_log(n)
        print(f"{p:2d} reads, terminal order has {(s-L).bit_length()} bits")


def inverse(rows):
    n = len(rows)
    a = [list(map(F, row)) + [F(i == j) for j in range(n)]
         for i, row in enumerate(rows)]
    det = F(1)
    for i in range(n):
        k = next(k for k in range(i, n) if a[k][i])
        if k != i:
            a[k], a[i] = a[i], a[k]
            det *= -1
        pivot = a[i][i]
        det *= pivot
        a[i] = [x/pivot for x in a[i]]
        for j in range(n):
            if i != j:
                a[j] = list(add(a[j], a[i], -a[j][i]))
    assert det.denominator == 1
    return abs(int(det)), [r[n:] for r in a]


def apply(rows, x):
    return tuple(dot(row, x) for row in rows)


def original_coordinates():
    # Three successive changes of basis, with shared raw positions in
    # different children and disjoint positions inside each child.
    n = 12
    basis = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    frozen, live = [], basis
    scales = []
    for groups, observe, discard, width in (
        ([(0,1), (2,3), (4,5), (1,2), (3,4), (5,6), (6,7), (8,9), (10,11)],
         (2,0,-3,1,0,0,4,2,0,0,1,3), [], 3),
        ([(0,1), (2,), (3,4), (5,), (6,7), (8,)],
         (0,3,-1,2,0,1,0,2,-1,4,3,0), [], 2),
        ([(0,1), (2,3)], (1,2,0,-3,5,1,-4,0,0,0,3,2), [4], 1),
    ):
        _, old_inv = inverse(frozen + live)
        new = [tuple(sum(live[i][j] for i in group) for j in range(n))
               for group in groups]
        for start in range(0, len(new), width):
            assert all(sum(column) <= 1 for column in zip(*new[start:start+width]))
        rows = frozen + [observe] + [live[i] for i in discard]
        assert rank(rows + new) == len(rows) + len(new)
        for e in basis:
            if rank(rows + new + [e]) > len(rows) + len(new):
                rows.append(e)
        assert len(rows) + len(new) == n
        q, inv = inverse(rows + new)
        scales.append(q)
        for i in range(len(new)):
            v = tuple(int(i == j) for j in range(len(new)))
            raw = mul(q, apply(inv, (0,) * len(rows) + v))
            assert all(x.denominator == 1 for x in raw)
            w = apply(live, raw)
            assert apply(old_inv, (0,) * len(frozen) + w) == raw
            assert apply(rows, raw) == (0,) * len(rows)
            assert apply(new, raw) == mul(q, v)
            assert not dot(observe, raw)
        frozen, live = rows, new
    return scales


def menus():
    # k=2, m=4. One block has two independently priced stars.
    # The second block is another copy on disjoint inputs.
    values = (-1, 0, F(3, 2), 2, 3)
    total = ties = 0
    for prices in product(values, repeat=6):
        rows = prices[:3], prices[3:]
        a = [max(max(0, p), max(q, r)) for p, q, r in rows]
        b = [max(2, x) for x in a]
        left, right = 1 + sum(a), sum(b)
        # Direct pair of optional star choices in each branch.
        scores = [base + x + y for base, dummy in ((1, 0), (0, 2))
                  for x in (dummy,) + rows[0] for y in (dummy,) + rows[1]]
        assert max(scores) == max(left, right)
        assert (left == right) == (max(scores[:16]) == max(scores[16:]))
        ties += left == right
        total += 1
    assert ties
    return total, ties


if __name__ == "__main__":
    parameters()
    print("integer section determinants:", *original_coordinates())
    print("transcripts, word checks, suppressed high scores:", *three_reads())
    print("two-star price tuples, branch ties:", *menus())
