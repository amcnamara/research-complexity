"""Check the matching-label calculation by enumeration of finite laws."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from math import prod, log
from control import bits, weight, matchings


def components(m, other):
    s = [{i} for i in range(2*len(m))]
    for i, j in m + other:
        together = s[i] | s[j]
        for k in together:
            s[k] = together
    return len({min(block) for block in s})


def distribution(m, p):
    law = {}
    for row in bits(len(m)):
        f = [0]*(2*len(m))
        for x, (i, j) in zip(row, m):
            f[i] = f[j] = x
        law[tuple(f)] = weight(row, p)
    return law


def divergence(a, q):
    return sum(float(v)*log(v/q[f]) for f, v in a.items())


def check(n):
    pairs = list(matchings(range(n)))
    N = n//2
    cs = {(m, a): components(m, a) for m in pairs for a in pairs}
    for m in pairs:
        counts = Counter(cs[m, a] for a in pairs)
        assert counts[N] == 1
        for t in (2, n, n+1):
            v = R(sum(t**j*b for j, b in counts.items()), len(pairs))
            assert v == prod(R(t+2*i, 1+2*i) for i in range(N))
    for p in (R(1, 4), R(1, 2)):
        q = {f: weight(f, p) for f in bits(n)}
        laws = {m: distribution(m, p) for m in pairs}
        for (m, a), j in cs.items():
            x, y = laws[m], laws[a]
            assert sum(x[f]*y[f]/q[f] for f in x.keys() & y.keys()) == 2**j
        divergences = []
        # No description, a named partner, the entire matching.
        for describe in [lambda m: (), lambda m: m[0][1], lambda m: m]:
            groups = defaultdict(list)
            for m in pairs:
                groups[describe(m)].append(m)
            d = 0
            entropy = 0
            for cell in groups.values():
                prob = R(len(cell), len(pairs))
                a = defaultdict(R)
                for m in cell:
                    for f, v in laws[m].items():
                        a[f] += v/len(cell)
                z = sum(v*v/q[f] for f, v in a.items())
                assert z == R(sum(2**cs[m, b] for m in cell for b in cell), len(cell)**2)
                local = divergence(a, q)
                assert local <= log(z)+1e-12
                d += float(prob)*local
                entropy -= float(prob)*log(prob)
            assert d <= log(2)/log(n)*(N*(log(4)+1)+entropy)+1e-12
            divergences.append(d)
        assert abs(divergences[-1]+N*(float(p)*log(p)+float(1-p)*log(1-p))) < 1e-11
        print(f"n={n}, ordered pairs={len(cs)}, p={p}: " +
              " ".join(f"{d:.8f}" for d in divergences))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    for n in (2, 4, 6, 8):
        check(n)
