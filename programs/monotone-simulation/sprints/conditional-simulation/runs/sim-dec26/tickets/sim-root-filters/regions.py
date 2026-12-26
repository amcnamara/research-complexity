"""Paired finite experiment for the multi-region patch and the shared names."""
from collections import Counter
from itertools import combinations, product
from math import comb

r = 4
s, D, d0 = r-1, 3*r, 14
a = 3
l = d0 + a*(s-1)
I = (1 << l) - 1
regular = [((1 << a)-1) << (d0+j*a) for j in range(s-1)]
removed = [sum(1 << j for j in u) for u in combinations(range(d0), D)]
N = len(removed)


def stock(i):
    # Consecutive indices share one first-block position.
    b = l + i*D
    return ((1 << (D+1))-1) << b


def singles(i):
    return [1 << (l + N*D + 1 + i*(s-1) + j) for j in range(s-1)]


extras = [stock(i) | sum(singles(i)) for i in range(N)]
term = [(I ^ B) | u for B, u in zip(removed, extras)]
e = 1 << (l+N*(D+s-1)+1)
pool = e * 15  # e and three variable filler positions
Q = [j | pool for j in term]
m = pool.bit_length()
fillers = [pool ^ e ^ (e << i) for i in range(1, 4)]
p = l+2


def supplier(x, u):
    # A positive head for the one-witness control ignores the ideal child.
    win = x & I == I
    live = x.bit_count()+u >= m
    g = (x & ~I) and x.bit_count()+u-int(win) >= m and all(
        (x & ~q).bit_count() > r for q in Q)
    active = [j for q, j in zip(Q, term)
              if (x & q).bit_count()+u >= m and (x & j).bit_count() >= l]
    out, addr, head = (x, min(2*u, m+s), 3*win) if g else (0, 0, 0)
    if live and win:
        active.append(I)
    for j in active:
        out |= x & j
        addr, head = max(addr, m-l), head | 2
    return out, addr, head


def positions(x):
    while x:
        bit = x & -x
        yield bit
        x ^= bit


def omissions(row):
    return [list(positions(regular[j] | singles(row)[j])) for j in range(s-1)]


def clones(i):
    for choice in product(*omissions(i)):
        yield term[i] ^ sum(choice) ^ (stock(i) & -stock(i))


def exercise():
    pairs = traces = 0
    for i, j in product(range(N), repeat=2):
        if i == j:
            continue
        assert (stock(i) & stock(j)).bit_count() < r
        assert (term[i] & Q[j]).bit_count()+r < l
        pairs += 1
    for F in fillers:
        assert supplier(F | I, m-p) == (I, m-l, 2)
        for i, J in enumerate(term):
            high = F | e | J
            assert supplier(high, m-p) == (J, m-l, 2)
            assert supplier(J, m-l+1) == (J, m-l, 2)
            unique = set()
            for W in clones(i):
                x = W | F
                assert not (x & ~high) and x & I != I and x.bit_count() == p
                assert supplier(x, m-p) == (W, m-l, 2)
                assert supplier(W, m-l+1) == (W, m-l, 2)
                assert supplier(x, m+r-p) == (W, m-l, 2)
                unique.add(W)
                traces += 1
            assert len(unique) == (a+1)**(s-1)
    print("overlap comparisons, low replays, high replays", pairs, traces, N*len(fillers))


def certificates():
    # Every named set of at most two coordinates, with identical incidences batched.
    outside = Counter(sum(1 << i for i in range(N) if (removed[i] | extras[i]) & v)
                      for v in positions((1 << m)-1))
    avoid = lambda support: N-support.bit_count()
    worst = [N, min(map(avoid, outside)), N]
    tests = 0
    for u, v in product(outside, repeat=2):
        if u == v and outside[u] == 1:
            continue
        tests += outside[u]*(outside[v]-int(u == v))
        worst[2] = min(worst[2], avoid(u | v))
    assert tests == m*(m-1)
    assert worst == [comb(d0-t, D) for t in (0, 1, 2)]
    print("ordered tag pairs, minimum avoidances out of", N, "regions", tests, worst)
    checked = 0
    for i in range(N):
        words = list(clones(i))
        choices = list(positions(sum(regular)))
        for t in range(3):
            for fixed in combinations(choices, t):
                assert sum(w & sum(fixed) == sum(fixed) for w in words) == \
                    (a+1-(sum(fixed) & regular[0]).bit_count()) * \
                    (a+1-(sum(fixed) & regular[1]).bit_count())
                checked += 1
    print("simultaneous restrictions of rotations", checked)


if __name__ == "__main__":
    exercise()
    certificates()
