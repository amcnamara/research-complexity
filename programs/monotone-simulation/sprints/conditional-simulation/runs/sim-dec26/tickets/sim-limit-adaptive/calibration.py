"""Exact checks for the binned-count comparison. No randomness or instance solving."""
from itertools import product
from math import comb


def bucket(z, a, b):
    return (z + b - a) // b


def select(q, x, a, b):
    K = 2**q-1
    comp = 0
    for j in range(q):
        half = 2**(q-1-j)
        guard = x+b*comp >= a+b*(K-half)
        comp += half*(1-int(guard))
    choices = [t for t in range(K+1)
               if (t == 0 or x >= a+(t-1)*b) and comp >= K-t]
    assert choices == [bucket(x, a, b)]
    return choices[0]


def compare():
    tested = 0
    for q, b in product(range(1, 5), range(1, 8)):
        K = 2**q-1
        m = b*K
        for a in range(1, b+1):
            for x in range(m+1):
                t = select(q, x, a, b)
                for y in range(m+1):
                    u = bucket(y, a, b)
                    for strict in (0, 1):
                        k = t+strict
                        raw = k == 0 or (k <= K and y >= a+(k-1)*b)
                        assert raw == (t+strict <= u)
                        assert raw != (u+1-strict <= t)
                        tested += 1
    return tested


def tiny():
    # Enumerate the two counts independently by enumerating their source
    # draws. Six synthetic marks already suffice to test ties and repeats.
    tested = 0
    for N, q, b in [(4, 1, 3), (3, 2, 2), (5, 2, 1), (2, 3, 1)]:
        K = 2**q-1
        m = b*K
        marks = [sorted(w) for w in product(range(1, N+1), repeat=m)]
        for W in range(N+1):
            counts = [sum(r <= W for r in s) for s in marks]
            hist = [counts.count(x) for x in range(m+1)]
            for D in range(1, N+2):
                total = baseline = gain = loss = positive = negative = 0
                for x, mult in enumerate(hist):
                    if not mult:
                        continue
                    for a in range(1, b+1):
                        t = select(q, x, a, b)
                        for s, y in zip(marks, counts):
                            for mode in (0, 1):
                                k = t+mode
                                L = (0 if not k else N+1 if k > K
                                     else s[a-1+(k-1)*b])
                                raw = t+mode <= bucket(y, a, b)
                                assert raw == (W >= L)
                                total += mult
                                baseline += raw*mult
                                gain += (W < L <= W+D)*mult
                                loss += (L <= W < L+D)*mult
                                for lo in (L-D, L):
                                    positive += (W >= lo)*mult
                                    negative += (W >= lo+D)*mult
                                tested += 1
                assert 2*baseline == total
                assert positive == total+gain and negative == total-loss
                assert gain and loss
    return tested


def masses(r, low, high):
    """Integer binomial masses with denominator (low+high)**r."""
    return [comb(r, j)*low**j*high**(r-j) for j in range(r+1)]


def near(A, B, b):
    sums = [0]
    for n in B:
        sums.append(sums[-1]+n)
    return sum(v*(sums[min(i+b-1, len(B))]-sums[max(0, i-b+2)])
               for i, v in enumerate(A))


def rates():
    # Integrate the sufficient events in the two lower bounds by exact
    # integer arithmetic. Entries count assignments, including multiplicity.
    checked = 0
    N = 2**19
    for q, D, W in product((1, 2), (1, 3, 11), (N//3+1, N//2, 2*N//3-1)):
        K = 2**q-1
        b, m = 64*K, 64*K*K
        assert 64*m*(D+1) <= N
        X = masses(m, W, N-W)
        for left in (W-D, W):
            J = masses(m-1, left, N-D-left)
            # Exactly one in the interval, near, chosen rank, correct mode.
            good = m*D*near(J, X, b)
            assert 8*N*good >= K*D*(2*b)*N**(2*m)
            checked += 1
        Z = masses(m-1, W, N-W-1)
        Y = masses(m, W-D-1, N-W-D-1)
        good = m*near(Z, Y, b)
        assert 8*N*good >= K*(2*b)*N**(2*m)
        checked += 1
    return checked


if __name__ == "__main__":
    print("selector comparisons", compare())
    print("tiny weighted cases", tiny())
    print("sufficient event bounds", rates())
