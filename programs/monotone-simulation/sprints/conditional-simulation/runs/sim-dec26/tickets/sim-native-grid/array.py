"""Finite controls for the incidence, wires, and weighted list count."""
from collections import Counter
from itertools import combinations
from random import Random

S = 4
B = S*S
MAIN = B*B
N = MAIN + 2*B  # omit untouched second-copy bits, each transmitted twice


def mul(x, y):
    # GF(4), polynomial basis modulo X^2 + X + 1.
    v = (y if x & 1 else 0) ^ (y << 1 if x & 2 else 0)
    return v ^ (7 if v & 4 else 0)


def graph(sparse):
    rows = [[] for _ in range(B*S)]
    cols = [[] for _ in range(B*S)]
    balanced = set()
    for i in range(B*S):
        x, yz = divmod(i, B)
        y, z = divmod(yz, S)
        for t in range(S):
            edge = i*S+t
            r = (t*B+(y ^ mul(t, x))*S+(z ^ mul(t, mul(x, x)))
                 if sparse else t*B+yz)
            rows[i].append(edge)
            cols[r].append(edge)
            if (x+t) % S < S//2:
                balanced.add(edge)
    assert all(len(g) == S and len(set(g) & balanced) == S//2 for g in rows+cols)
    assert max(len(set(g) & set(h)) for g in rows for h in cols) == 1
    pairs = [frozenset(j for j, h in enumerate(cols) if set(h) & set(g)) for g in rows]
    assert max(len(g & h) for g, h in combinations(pairs, 2)) == (1 if sparse else S)
    return rows, cols, balanced


def probes(salt):
    a = {(p, j): {((p+(2*t+salt)*j) % B)*S+t for t in range(S)}
         for p in range(B) for j in range(2)}
    for j in range(2):
        assert len(set.union(*(a[p, j] for p in range(B)))) == B*S
    assert max(len(x & y) for x, y in combinations(a.values(), 2)) <= 1
    return a


L, R = probes(1), probes(3)


def wire(rows, cols, x):
    # Scaled export ranks 3,4. The remaining pool has eight wires.
    a = [sum(i in x for i in g) for g in rows]
    b = [sum(i in x for i in g) for g in cols]
    pool = [sum(min(2, t) for t in a[p*S:(p+1)*S]) for p in range(B)]
    output = [t >= j for t in b for j in (1, 2)]
    output += [t >= j for t in pool for j in range(1, 7)]
    output += [i in x for i in range(MAIN, N)]
    required = []
    for (p, j), left in L.items():
        flag = pool[p] >= 7+j
        for other in ([a[v] >= 3+j for v in left] +
                      [b[v] >= 3+j for v in R[p, j]] + [MAIN+2*p+j in x]):
            output.append(flag and other)
            flag = flag or other
        required.append(flag)
    output.extend(required)
    assert len(output) == 2*N and sum(output) == 2*len(x)
    return output, required


def check_wires(rng):
    steps = pivots = 0
    for sparse in [False, True]:
        rows, cols, balanced = graph(sparse)
        for _ in range(24):
            order = list(range(N))
            rng.shuffle(order)
            x = set()
            f, _ = wire(rows, cols, x)
            for i in order:
                x.add(i)
                y, _ = wire(rows, cols, x)
                assert all(a <= b for a, b in zip(f, y))
                assert sum(a != b for a, b in zip(f, y)) == 2
                f = y
                steps += 1
        x = balanced | set(range(MAIN, N, 2))
        assert all(wire(rows, cols, x)[1])
        for i in balanced:
            _, req = wire(rows, cols, x-{i})
            assert [v for v, bit in enumerate(req) if not bit] == [2*(i//B)+1]
            pivots += 1
    return steps, pivots


def weights(rng):
    count = 0
    for lists in (list(L.values()), list(R.values())):
        for _ in range(500):
            w = [rng.randrange(5) for _ in range(B*S)]
            total = sum(w)
            for t in range(1, 13):
                heavy = [g for g in lists if sum(w[i] for i in g) >= t]
                q = len(heavy)
                n = Counter(i for g in heavy for i in g)
                h1 = sum(w[i]*n[i] for i in n)
                h2 = sum(w[i]*n[i]**2 for i in n)
                assert (q*t)**2 <= h1*h1 <= total*h2
                assert h2 <= q*total+q*q*max(w)  # intersection bound one
                count += 1
    return count


def dimensions():
    for ell in range(6, 100):
        u = 2**ell
        s, b = u*u, u**4
        P, k = 2*b*b, 4*b
        assert b*u*ell <= b*b and 3*b+s*ell <= k and k*k == 8*P
        assert s//2+2**((3*ell+1)//2)+u <= s
        assert b//2+u <= b-s*u
        assert b//2 * (b//2) == P//8
    return 94


if __name__ == "__main__":
    random = Random(407)
    print("wire edges, planted pivots", check_wires(random))
    print("weighted lists", weights(random))
    print("dimensions", dimensions())
