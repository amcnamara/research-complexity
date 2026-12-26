"""Exact integer checks for the yes-only multiset comparison. Python 3, stdlib."""
from functools import lru_cache
from itertools import product
from math import comb
from random import Random


def alloc(u, n):
    if n == 1:
        yield (u,)
        return
    for a in range(u+1):
        for tail in alloc(u-a, n-1):
            yield (a,) + tail


@lru_cache(None)
def profiles(k, d):
    P = 1 << d
    rows = []
    # Local entries are probabilities times two. Use the path directly.
    for eps in product((-1, 1), repeat=k):
        lists = []
        for t in range(P):
            high, low = [], []
            for node in range(1, P):
                width = P >> (node.bit_length()-1)
                offset = t - (node*width-P)
                A = int(offset >= 0) + int(offset >= width)
                B = 2*int(offset >= width//2)
                for s in eps:
                    high.append(A if s > 0 else B)
                    low.append(B if s > 0 else A)
            lists.append((high, low))
        for a, b in zip(lists, lists[1:]):
            assert all(x <= y for first, second in zip(a, b)
                       for x, y in zip(first, second))
        rows.append((eps, lists))
    return rows


def check(G, k, d, m, counts, a, b, seed):
    # a/b is the mass of comparator negatives. Other negatives and
    # unassigned positives may choose arbitrary list-independent bits.
    P = 1 << d
    width = (P-1)*k
    n = width*G
    u = sum(counts)
    assert 0 <= a <= b and b > 0 and n <= m and len(counts) == n+2
    weights = [1]*n + [2*m-n]
    x = [2*m*b*v-u*a for v in counts[:n]]
    heavy = u <= m and 2*a >= b
    if heavy:
        assert min(map(abs, x))*2 >= u*b
    clip = 7
    base = 4*m*u*(b-a)
    across = 0
    for g in range(G):
        signal = score = 0
        amt = [0]*k
        lo = width*g
        hi = lo+width
        # A type belonging to an earlier block contributes one. Slack
        # is in block zero and has the all-zero profile there.
        prev = 2*sum(counts[:lo]) + 2*(g > 0)*counts[n]
        target_prev = 2*lo + 2*(g > 0)*weights[n]
        cur = counts[lo:hi]
        for t in range(P):
            vec = [0]*k
            node = 1
            for power in reversed(range(d)):
                right = (t >> power) & 1
                for i in range(k):
                    vec[i] += (1-2*right)*x[lo+(node-1)*k+i]
                node = 2*node+right
            amt = [p+abs(v) for p, v in zip(amt, vec)]
            cost = 0
            ybit = (seed+5*g+7*t) % (counts[n+1]+1)
            nbit = (3*seed+g+2*t) % (b-a+1)
            for j, (eps, lists) in enumerate(profiles(k, d)):
                D = []
                for which, row in enumerate(lists[t]):
                    yes = prev + sum(p*v for p, v in zip(row, cur)) + 2*ybit
                    goal = target_prev + sum(row)
                    delta = 2*m*b*yes - u*(a*goal + 4*m*nbit)
                    other = 2*sum(counts[hi:n]) + 2*(g == 0)*counts[n]
                    revyes = (other + sum((2-p)*v for p, v in zip(row, cur))
                              + 2*(counts[n+1]-ybit))
                    revgoal = (2*(n-hi) + 2*(g == 0)*weights[n]
                               + sum(2-p for p in row))
                    revdelta = 2*m*b*revyes - u*(a*revgoal + 4*m*(b-a-nbit))
                    assert revdelta == -delta
                    D.append(delta)
                    # Unequal address probabilities in units of 1/17.
                    f = 1+(3*t+5*j+g+which) % 17
                    r = 1+(2*t+7*j+2*g+which+4) % 17
                    pair = f*max(0, base+clip*delta) + r*max(0, base+clip*revdelta)
                    assert pair >= base + clip*abs(delta)
                    score += pair
                dot = sum(sign*v for sign, v in zip(eps, vec))
                assert D[0]-D[1] == dot
                cost += abs(dot)
            assert 3*cost*cost >= 4**k * sum(v*v for v in vec)
            signal += cost
        assert score >= 2*base*P*2**k + clip*signal
        if heavy:
            walk = sum(comb(d, i)*abs(d-2*i) for i in range(d+1))
            assert 2*min(amt) >= u*b*walk
            assert 12*signal**2 >= 4**k*k*(u*b*walk)**2
        across += score
    if u <= m:
        assert across > 0
    else:
        assert u == 2*m and across == 0


def lengths():
    tested = short = 0
    for k, d, B in product((1, 2, 4, 17), range(1, 6), range(1, 257)):
        P = 1 << d
        if P*P > B:
            continue
        for m in (1, 2*k*P-1, 2*k*P, 2*k*P+1, B//P, k*B, 3*k*B, B**2):
            if m < 2*k*P:
                G, L, n = 1, P**2, 1
                assert 2*k*G*L > P*m
            else:
                G = min(m//(2*k*P), B//P)
                L = P*min(P, B//(P*G))
                n = G*k*(P-1)
                if 2*G*L < B:
                    assert L == P**2 and 4*k*G*L > P*m
                    short += 1
            assert 1 <= G*L <= B and 1 <= n <= max(1, m-1)
            tested += 1
    return tested, short


if __name__ == "__main__":
    total = ties = 0
    for G, k, d, m in [(1, 1, 1, 1), (2, 1, 2, 7), (2, 2, 1, 5), (3, 1, 1, 5)]:
        n = G*k*((1 << d)-1)
        for u in range(1, m+1):
            for counts in alloc(u, n+2):
                for a, b in ((0, 1), (3, 7), (1, 2), (7, 11), (1, 1)):
                    check(G, k, d, m, counts, a, b, total)
                    total += 1
        check(G, k, d, m, [1]*n+[2*m-n, 0], 1, 1, 0)
        ties += 1
    print("small count and mass comparisons, exact ties", total, ties)
    rng = Random(1859)
    large = 0
    for G, k, d in ((3, 2, 5), (4, 1, 7), (3, 3, 3)):
        n = G*k*((1 << d)-1)
        for seed in range(24):
            m = n+1+seed
            counts = [0]*(n+2)
            for _ in range(rng.randint(1, m)):
                counts[rng.randrange(3 if seed % 2 else n+2)] += 1
            check(G, k, d, m, counts, rng.randint(0, 101), 101, seed)
            large += 1
    print("larger comparisons", large)
    print("integer choices including short large-denominator phases", *lengths())
