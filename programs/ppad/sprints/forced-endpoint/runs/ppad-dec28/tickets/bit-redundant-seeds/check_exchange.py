"""Check controls, charges, adaptive leaf masses, and the coupling obstruction."""
from collections import Counter, defaultdict
from itertools import permutations, product
from fractions import Fraction
from random import Random


def check_exchanges(n):
    # s=0, active red 1..n, red spares n+1..2n, blue spares 2n+1..4n-1.
    s = 0
    def table(edges):
        S, P = list(range(4*n)), list(range(4*n))
        for x,y in edges:
            assert x != y and S[x] == x and P[y] == y
            S[x], P[y] = y,x
        assert P[s] == s and S[s] != s and P[S[s]] == s
        starts = {i for i in range(4*n) if P[S[i]] == i != S[P[i]]}
        stops = {i for i in range(4*n) if S[P[i]] == i != P[S[i]]}
        return tuple(zip(S,P)), starts, stops

    def diff(x,y):
        return {i for i in range(4*n) if x[i] != y[i]}

    charges = defaultdict(Counter)
    cases = 0
    for f in permutations(range(n+1)):
        if any(i == v for i,v in enumerate(f)):
            continue
        t = f.index(s)
        base = [(i,v) for i,v in enumerate(f) if i != t]
        first, starts, stops = table(base)
        assert starts == {0} and stops == {t}
        for i,r in enumerate(v for v in range(1,n+1) if v != t):
            u = f[r]
            if u == t:
                continue
            cases += 1
            g = list(f)
            g[t],g[r] = g[r],g[t]
            g = tuple(g)
            assert all(i != v for i,v in enumerate(g)) and g[t] == u != r == g.index(s)
            second, starts, stops = table([(i,v) for i,v in enumerate(g) if i != r])
            assert starts == {0} and stops == {r}
            red, starts, stops = table([(i,v) for i,v in base if i != r])
            assert starts == {0,u} and stops == {t,r}
            a,b,c = [2*n+1+(i+j) % (n-1) for j in range(3)]
            blue, starts, stops = table(base+[(t,a),(b,c)])
            assert starts == {0,b} and stops == {a,c}
            assert diff(first,red) == {r,u} and diff(second,red) == {t,u}
            assert diff(red,blue) == {r,u,t,a,b,c}
            charges[f].update([r,u,a,b,c])
            charges[g].update([t,u])
    assert cases >= (n-2)*len(charges)
    assert all(max(items.values()) <= 4 for items in charges.values())
    print(f"4n={4*n} controls={len(charges)} exchanges={cases}")


def parity(z):
    return z.bit_count() % 2


def coupling():
    # The first admissible width. A direct sum of eight blocks of length
    # four has minimum weight four, exceeding the required distance two.
    k = 32
    matrix = [15 << (4*i) for i in range(8)]
    assert min(sum(r for i,r in enumerate(matrix) if mask >> i & 1).bit_count()
               for mask in range(1,256)) >= k//16
    touched = set()
    for v in range(256):
        for i in range(k):
            col = sum(((r >> i)&1) << j for j,r in enumerate(matrix))
            u = v ^ col
            assert v != u
            for addr in ((v,"forward",i),(u,"backward",i)):
                assert addr not in touched
                touched.add(addr)
    # Explicit maximum matching deficiency in the support of a minimum word.
    x = [z for z in range(16) if parity(z)]
    y = [z for z in range(16) if not parity(z)]
    for blocks in [[3,12],[3,4,8],[1,2,4,8]]:
        for mask in blocks:
            assert Counter(z & mask for z in x) == Counter(z & mask for z in y)
        # Select first odd block, preserving the whole read transcript.
        def neighbors(z):
            m = next(mask for mask in blocks if parity(mask & z))
            return {w for w in y if z & m == w & m}
        deficit = max(len(t)-len(set().union(*(neighbors(z) for z in t)))
                      for flag in range(1 << len(x))
                      for t in [[z for j,z in enumerate(x) if flag >> j & 1]])
        assert Fraction(deficit,len(x)) == Fraction(1,2**(len(blocks)-1))
    print(f"spare probes={len(touched)} block partitions=3")


def adaptive():
    # One bit per changed field in setup. Even after the leaf, every
    # two further positions per field are uniform for all field values.
    rng = Random(8)
    for trial in range(25):
        order = [rng.randrange(4) for _ in range(3)]
        def split(x):
            pos = [order[0]]
            pos.append(4+(order[1] ^ (x >> pos[0] & 1)))
            pos.append(8+(order[2] ^ (x >> pos[1] & 1)))
            return sum(1 << i for i in pos)
        leaves = defaultdict(Counter)
        for x in range(4096):
            v = tuple(parity((x >> (4*j)) & 15) for j in range(3))
            m = split(x)
            leaves[v][m,x&m] += 1
        assert len(leaves) == 8 and all(len(c)==8 and set(c.values())=={64}
                                        for c in leaves.values())
        assert all(c == leaves[0,0,0] for c in leaves.values())
        # Couple by a fixed flip on a last unread bit of each changed field.
        for x,yval in product(range(4096), range(8)):
            a = split(x)
            y = x
            for j in range(3):
                if parity((x >> (4*j)) & 15) != (yval >> j & 1):
                    y ^= 1 << max(i for i in range(4*j,4*j+4) if not a >> i & 1)
            assert split(y) == a and x & a == y & a
            assert all(parity((y >> (4*j)) & 15) == (yval >> j & 1) for j in range(3))
    print("adaptive prefix pairs=819200")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for n in range(4,8):
        check_exchanges(n)
    coupling()
    adaptive()
