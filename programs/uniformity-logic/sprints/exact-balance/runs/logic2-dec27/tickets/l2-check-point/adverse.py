"""Adverse checks on lengths, finite populations and prefix errors only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def constants():
    # Weighted derivative t*d/dt of the unrestricted row factors.
    t = F(64, 125)
    a = t / (1-t)
    P = t*a*a
    G = P*(1+t+t*t)
    dP = P*(3+2*a)
    dG = dP*(1+t+t*t) + P*(t+2*t*t)
    C = t*a**3 * ((5+3*a)/(1-P) + (dP+P*dG*a)/(1-P)**2)
    assert 0 < P < G < 1 and C < 31 and (2*t)**30 > 2
    print("unrestricted triple, moment upper bound", G, C)


def seams():
    # Test even Q=N. The asymptotic time and seed bounds use Q=o(N).
    count = 0
    for j in range(2, 12):
        N = 1 << (j-2)
        for s in range(j-1):
            Q = 1 << s
            for r in range(N, 2*N):
                for i in range(Q):
                    length = 4*(r-r % Q)+i
                    assert 4*N <= length < 8*N
                    assert Q*(length//(4*Q))+r % Q == r
                    count += 1
    print("shell slots", count)


def pair_law():
    # Small samples, including repeated words and windows that overlap.
    total = repeated = 0
    for r in range(1, 5):
        size = 1 << r
        M = 6
        pairs = list(combinations(range(M), 2))
        hist = [Counter() for _ in pairs]
        for mask, seq in product(range(size), range(1 << (r+M-1))):
            words = [mask ^ ((seq >> i) & (size-1)) for i in range(M)]
            repeated += len(set(words)) < M
            total += 1
            for bucket, (i, j) in zip(hist, pairs):
                bucket[words[i], words[j]] += 1
        for bucket in hist:
            assert len(bucket) == size**2 and set(bucket.values()) == {1 << (M-1)}
    print("seeds, seeds with repeated outputs", total, repeated)


def votes():
    # Every free pattern, including nonmonotone ones. At each forced index,
    # concentrate the largest minority at a fixed or a rotating offset.
    count = nonmono = 0
    Q = 8
    for q in (4, 8, 16, 32):
        for n in range(257):
            high, free = set(), []
            for i in range(1, q):
                if 256*(i-1) < q*n < 256*(i+1):
                    free.append(i)
                    continue
                truth = int(q*n >= 256*(i+1))
                for start in (0, i % Q):
                    wrong = {(start+j) % Q for j in range(Q//2-1)}
                    ones = sum(truth ^ (j in wrong) for j in range(Q))
                    assert (ones > Q//2) == truth
                if truth:
                    high.add(i)
            for flags in product([0, 1], repeat=len(free)):
                yes = high | {i for i, flag in zip(free, flags) if flag}
                last = max(yes, default=0)
                assert abs(n*q-last*256) <= 512
                nonmono += last != len(yes)
                count += 1
    assert nonmono
    print("all gap patterns, nonmonotone", count, nonmono)


def windows():
    # Two empty quarters, arbitrary jumps in between, and extra jumps
    # immediately outside. No assumed behavior of a machine.
    cuts = spikes = 0
    for d, tail, K in product((1, 2, 3), range(2, 10), (9, 12, 18)):
        p = 2*d
        ell = tail+2*K+1
        J, B = 1 << ell, 1 << tail
        A = 2*J-2*B  # last pair in a synthetic band
        def S(i):
            return 2*(2*i+4+(i+2)**d)**2
        l, r = S(A), S(A+B)
        Q = B * J**(p-1) // 4
        assert l+Q <= S(A+B//4) < r
        assert r+Q <= S(A+B+B//4)
        steps = [S(A+t) for t in range(B//4, B) if t % 3]
        actual = [S(A-1)] + steps + [S(A+B+B//4)]
        def C(t):
            return sum(s <= t for s in actual)
        for i in (0, Q//2, Q-1):
            assert C(r+i)-C(l+i) == len(steps)
        for pos in (l-1, l, l+Q-1, l+Q, r-1, r, r+Q-1, r+Q):
            for error in (-Q*Q, -1, 1, Q*Q):
                # Direct count of the offsets carrying a spike in the difference.
                def affected(base):
                    return max(0, min(base+Q, pos+1)-max(base, pos))
                change = error*(affected(r)-affected(l))
                assert abs(change) <= abs(error)
                assert (abs(change) == abs(error)) == (pos in (l, l+Q-1, r, r+Q-1))
                spikes += 1
        # Include a signed error in the aggregate as well as displacement.
        for X, delta in product((l, l+1, steps[0], steps[0]+1, r-1, r, r+1, 2*r),
                                (-len(steps), -1, 0, len(steps)+1)):
            knots = sorted({0, X, *(x for x in steps+[r] if x < X)})
            area = sum((b-a)*abs(sum(s <= a for s in steps)
                                 - (len(steps)+delta)*(r <= a))
                       for a, b in zip(knots, knots[1:]))
            travel = sum(min(r, X)-min(s, X) for s in steps)
            assert area == travel+abs(delta)*max(0, X-r)
            cuts += 1
    print("signed placement cuts, endpoint and exterior spikes", cuts, spikes)


def budgets():
    count = 0
    for m in (32, 127, 256, 513, 1024):
        for R in (2**(m-1)+1, 2**m-1, 2**m):
            assert (R-1).bit_length() == m
            assert (4*R).bit_length() == m+2+(R == 2**m)
            for u in range(1, m+1):
                for U in (1, (u+1)//2, u):
                    K = (9*U+7)//8
                    v = u//8
                    f = m+U+v
                    ell = 2*K+2*R+f+2
                    p, h0 = 6, 19
                    h = p*ell+h0
                    w = ell-2*K-1+(p-1)*ell-2
                    assert h >= 1 << m
                    loss = 2*(h-w-(R-1))+ell+2*u-m-10*u
                    assert loss == 2*h0+10+6*K+f-m-8*u
                    assert 8*loss+u <= 16*h0+128
                    count += 1
    print("squared reverse margins", count)


if __name__ == "__main__":
    constants()
    seams()
    pair_law()
    votes()
    windows()
    budgets()
