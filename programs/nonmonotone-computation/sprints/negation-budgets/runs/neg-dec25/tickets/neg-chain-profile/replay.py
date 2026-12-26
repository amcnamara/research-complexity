"""Exact checks of the prescribed profiles and decision-tree count. No search for circuits."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


def edges():
    feasible = tight = 0
    for rise in range(7):
        g = [int(i >= rise) for i in range(6)]
        for y in product((0, 1), repeat=6):
            if any(y[i] > y[i+1] and g[i] == g[i+1] for i in range(5)):
                continue
            feasible += 1
            a, b, c = (y[i]-y[i+1] for i in (0, 2, 4))
            other = g[0] + g[2]-g[1] + g[4]-g[3] + 1-g[5]
            assert 0 <= other <= 1-(a+b+c)
            if a+b+c == 1:
                tight += 1
                assert g == [0, a, a, a+b, a+b, 1]
    print("six-point traces", feasible, "tight", tight)


def traces(N):
    # Ordered words along one chain, without assuming symmetric laws.
    # Check which answer traces can coexist with the saturated drops.
    m = (N+1)//2
    k = m-3
    drops = (k, k+2, k+4)
    six, eight = [], []
    for rise in range(N+2):  # constants included
        for y in product((0, 1), repeat=N+1):
            if any(y[j-1] > y[j] and rise != j for j in range(1, N+1)):
                continue
            if sum(y[j-1]-y[j] for j in drops) != 1:
                continue
            if (y[k], y[k+2], y[k+3]) != (0, 0, 1):
                continue
            six.append((rise, y))
            assert rise in drops
            # Only the first type can pass below and only the last can
            # fail above. The extreme means force both inequalities tight.
            assert y[0] <= (rise == k) and y[-1] >= (rise != k+4)
            if y[0] == (rise == k) and y[-1] == (rise != k+4):
                eight.append((rise, y))
    expected = [
        (k, tuple(int(j >= m or j < k) for j in range(N+1))),
        (k+2, tuple(int(j >= m or j == k+1) for j in range(N+1))),
        (k+4, tuple(int(m <= j < k+4) for j in range(N+1))),
    ]
    assert eight == expected and len(six) > len(eight)
    print("rise and answer traces", N, "six conditions", len(six), "eight", len(eight))


def raw(N):
    # Explicit gate list. Reuse all prefix thresholds within a draw.
    m = (N+1)//2
    k = m-3
    dag = []

    def gate(op, i, j):
        dag.append((op, i, j))
        return N + 1 + len(dag)

    # 0, 1 are constant. Bits have indices 2,...,N+1.
    H = [1] + [0]*N
    for i in range(1, N+1):
        old = H[:]
        for j in range(1, i+1):
            H[j] = gate("or", old[j], gate("and", i+1, old[j-1]))
    assert len(dag) == N*(N+1)
    f = H[m]
    guards = [H[u] for u in (k, k+2, k+4)]
    out = []
    for i, h in enumerate(guards):
        inv = gate("not", h, h)
        if i == 1:
            inv = gate("and", inv, H[k+1])
        out.append(gate("or" if i < 2 else "and", f, inv))

    def charged(w):
        seen = set()
        stack = [w]
        while stack:
            u = stack.pop()
            if u > N+1 and u not in seen:
                seen.add(u)
                stack.extend(dag[u-N-2][1:])
        assert sum(dag[u-N-2][0] == "not" for u in seen) == 1
        assert len(seen) <= N*(N+1)+3
        return len(seen)

    costs = [charged(w) for w in out]
    for x in product((0, 1), repeat=N):
        v = [0, 1, *x]
        for op, i, j in dag:
            v.append(1-v[i] if op == "not" else
                     v[i] & v[j] if op == "and" else v[i] | v[j])
        w = sum(x)
        assert v[f] == (w >= m)
        for D, gamma in [(3, 1), (5, 1), (64, 2)]:
            d = (D-gamma)//2
            weights = d, gamma, d
            P = sum(a*v[b] for a, b in zip(weights, out))
            G = sum(a*v[b] for a, b in zip(weights, guards))
            row = min(5, max(0, w-k+1))
            assert P == [d, 0, gamma, 0, D, D-d][row]
            assert G == [0, d, d, d+gamma, d+gamma, D][row]
            assert 2*(P if v[f] else D-P) >= D+gamma
            assert 2*(d+gamma*v[f] if v[f] else D-d) == D+gamma
    print("raw", N, "words", 2**N, "costs", costs)


def grid():
    cases = 0
    for D in range(1, 33):
        for p, g in product(range(D+1), repeat=2):
            pairs = []
            for t in range(1, D+1):
                G, A, B = g >= t, g+p >= D+t, g+p >= t
                assert A <= G <= B
                pairs.append((G, A or (B and not G)))
            assert tuple(map(sum, zip(*pairs))) == (g, p)
            cases += 1
    print("integer common cuts", cases)


def trees(N=4):
    # Compare the actual average over every bit order to the layer formula.
    levels = [[i for i in range(1 << N) if i.bit_count() == w]
              for w in range(N+1)]
    edges = [(i, i | (1 << j)) for i in range(1 << N) for j in range(N)
             if not (i >> j) & 1]
    count = worst = 0
    for F in product((0, 1), repeat=1 << N):
        if any(F[i] > F[j] for i, j in edges):
            continue
        count += 1
        def leaves(order, lo=0, hi=(1 << N)-1):
            if F[lo] == F[hi]:
                return F[lo]
            b = 1 << order[0]
            return leaves(order[1:], lo, hi-b) + leaves(order[1:], lo+b, hi)
        costs = [leaves(o) for o in permutations(range(N))]
        means = [Q(sum(F[j] for j in L), len(L)) for L in levels]
        predicted = F[0] + sum(comb(N, w+1)*(means[w+1]-means[w]) for w in range(N))
        assert Q(sum(costs), len(costs)) == predicted <= comb(N, N//2)
        worst = max(worst, min(costs))
    print("monotone tables", count, "largest best-order leaf count", worst)
    assert (count, worst) == (168, 6)


def cubic(N):
    # Every partial assignment, by actual vertex counts in its layers.
    n, m = N-1, (N+1)//2
    full = (1 << N)-1
    masks = [0]*(N+1)
    for x in range(1 << N):
        masks[x.bit_count()] |= 1 << x
    contains = [sum(1 << x for x in range(1 << N) if x & (1 << i))
                for i in range(N)]
    coeff = [comb(n, j)*(2 if (j-m) % 3 == 0 else -1) for j in range(N)]
    # N times twice D. Avoid divisions by computing layer coefficients.
    C = [(coeff+[0])[j-1] - (coeff+[0])[j] for j in range(N+1)]
    W = [N*C[j]//comb(N, j) for j in range(N+1)]
    assert all(W[j]*comb(N, j) == N*C[j] for j in range(N+1))
    least, most = 0, 0
    for face in product((-1, 0, 1), repeat=N):
        bits = (1 << (full+1))-1
        for b, on in zip(face, contains):
            if b != -1:
                bits &= on if b else ~on
        score = sum(a*(bits & layer).bit_count() for a, layer in zip(W, masks))
        assert abs(score) <= 2*(N-face.count(-1))
        least, most = min(least, score), max(most, score)
    print("faces", N, 3**N, "range divided by", 2*N, (least, most))


if __name__ == "__main__":
    edges()
    grid()
    trees()
    for n in (9, 10):
        traces(n)
        raw(n)
        cubic(n)
