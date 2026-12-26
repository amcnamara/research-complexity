"""Check the complete small graph inside one HC band and adjacent depth factors."""
from itertools import combinations
from math import comb, isqrt


def placements():
    cases = 0
    for V in range(8, 221):
        N, target = comb(V, 2), (V+1)//2
        for m in range(2, V//4+1):
            for d in (m*m, N+1 if m == V//4 else (m+1)**2-1):
                assert min(isqrt(d), V//4) == m
                for k in range(2, m+1):
                    a = target-k
                    assert a >= 0 and m+a <= V
                    W = comb(a, 2)+a*m
                    end = W+comb(m, 2)
                    low = max(0, end-d+1)
                    assert 0 <= low <= W <= end < low+d <= N+1
                    cases += 1
    return cases


def graph_labels():
    # Tiny exhaustive check of threshold predicates via clique witnesses.
    # Each j-subset upstairs has binom(t-k,t-j) extensions through the
    # fixed clique. Isolates do not contribute at threshold t >= 2.
    cases = 0
    for m in (3, 4, 5):
        pairs = list(combinations(range(m), 2))
        tests = {j: [sum(1 << pairs.index(e) for e in combinations(S, 2))
                     for S in combinations(range(m), j)] for j in range(m+1)}
        for word in range(1 << len(pairs)):
            hits = [sum(word & mask == mask for mask in tests[j]) for j in range(m+1)]
            for V in (4*m, 4*m+1):
                t = (V+1)//2
                for k in range(2, m+1):
                    extended = sum(count*comb(t-k, t-j) for j, count in enumerate(hits))
                    assert (extended > 0) == (hits[k] > 0)
                    cases += 1
    return cases


def step():
    # Compare squared rates, omitting a cross-term of at most a factor two.
    cases = [0, 0, 0]
    for power in range(4, 15):
        for degree in (1, 2, 8):
            m = degree*(1 << power)
            for h in range(2, 9):
                L = m**(h-1)
                H = m*L
                b, c = L.bit_length()-1, H.bit_length()-1
                for q in range(1, 2*c+3):
                    def bill(B, j):
                        return ((1 << min(j, q))-1)**2+B**2*max(0, q-j)
                    lo, hi = bill(L, b), bill(H, c)
                    if q <= b:
                        assert hi == lo
                        cases[0] += 1
                    elif q <= c:
                        lhs, rhs = hi*(1+q-b), lo*(1 << (2*(q-b)))
                        assert rhs <= 4*lhs and lhs <= 4*rhs
                        cases[1] += 1
                    else:
                        lhs, rhs = hi*(1+q-b), lo*m*m*(1+q-c)
                        assert rhs <= 4*lhs and lhs <= 4*rhs
                        cases[2] += 1
    return cases


if __name__ == "__main__":
    print("band placements", placements())
    print("exact graphs with pins", graph_labels())
    print("adjacent scales, three regimes", *step())
