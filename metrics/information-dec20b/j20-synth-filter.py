"""Small exact checks of the block implementation and TV accounting."""
from fractions import Fraction as F
from itertools import product


def binary(p, y):
    return p if y else 1-p


def tv(p, q):
    return sum(abs(x-y) for x, y in zip(p, q, strict=True))/2


def kernel(noise, partial):
    # First bit fair and used in the transition. Second, if present,
    # is a noisy reading of the updated state.
    out = []
    for i in (0, 1):
        row = []
        for y in range(2 if partial else 4):
            a = y if partial else y//2
            state = i ^ a
            weight = F(1, 2) if partial else binary(noise, state ^ (y % 2))/2
            row.append([weight*int(z == state) for z in (0, 1)])
        assert sum(map(sum, row)) == 1
        out.append(row)
    return out


def test(noise, window, tail):
    blocks = [kernel(noise, False) for _ in range(4)]
    if tail:
        blocks.append(kernel(noise, True))
    n = 8+tail
    O, T = [], []
    for j, K in enumerate(blocks):
        A = [[sum(v) for v in row] for row in K]
        if j < 4:
            assert tv(*A) == 1-2*noise
        O.append(A)
        D = []
        for i, row in enumerate(K):
            action = []
            for y, v in enumerate(row):
                u = [x/A[i][y] for x in v] if A[i][y] else [F(1), F(0)]
                assert sum(u) == 1 and [x*A[i][y] for x in u] == v
                action.append(u)
            D.append(action)
        T.append(D)

    def predicted(b, j):
        return [sum(b[i]*O[j][i][y] for i in range(2))
                for y in range(len(O[j][0]))]

    def advance(b, j, y):
        return [sum(b[i]*T[j][i][y][l] for i in range(2)) for l in range(2)]

    def short(prefix):
        # j and block indices here are zero-based. Skip the observation at
        # j-window and apply its forced action to uniform.
        j = len(prefix)
        assert j > window
        a = j-window
        b = advance([F(1, 2)]*2, a, prefix[a])
        for s in range(a+1, j):
            y = prefix[s]
            u = [b[i]*O[s][i][y] for i in range(2)]
            z = sum(u)
            if not z:
                return None
            b = advance([x/z for x in u], s, y)
        return predicted(b, j)

    beta = F(1, 512*n)
    true, approx = {(): [F(1), F(0)]}, {(): F(1)}
    cumulative, before = F(0), F(0)
    null = 0
    for j, block in enumerate(blocks):
        nt, na = {}, {}
        expected = F(0)
        for p, row in true.items():
            mass = sum(row)
            q = [F(1, len(block[0]))]*len(block[0])
            ref = predicted([v/mass for v in row], j) if mass else q
            local = short(p) if j > window else (ref if mass else None)
            if local is None:
                assert mass == 0
                local = q
                null += 1
            smoothed = [(1-beta)*x+beta*y for x, y in zip(local, q)]
            assert sum(smoothed) == 1 and min(smoothed) >= beta/len(q)
            assert tv(local, smoothed) <= beta
            expected += mass*tv(ref, smoothed)
            for y, prob in enumerate(smoothed):
                nt[p+(y,)] = [sum(row[i]*block[i][y][l] for i in range(2))
                              for l in range(2)]
                na[p+(y,)] = approx[p]*prob
        true, approx = nt, na
        assert sum(map(sum, true.values())) == sum(approx.values()) == 1
        after = tv(list(map(sum, true.values())), list(approx.values()))
        assert after <= before + expected
        cumulative += expected
        assert after <= cumulative
        before = after
    if noise == 0 and window >= 2:
        assert cumulative <= n*beta
    return len(approx), null, int(cumulative > n*beta)


cases = [test(e, w, tail) for e, w, tail in
         product([F(0), F(1, 8), F(1, 2**80)], [1, 2, 3], [0, 1])]
assert sum(x[1] for x in cases) and sum(x[2] for x in cases)
print("chains, word leaves, default contexts, short windows over smoothing budget:",
      len(cases), *map(sum, zip(*cases)))
for a, b in product(range(33), repeat=2):
    # Affinity squared <= 1/2 by clearing a single radical.
    u = a*b
    v = (32-a)*(32-b)
    assert 1024-u-v >= 0 and (1024-u-v)**2 >= 4*u*v
print("1089 endpoint product controls")
