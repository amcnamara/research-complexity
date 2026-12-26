"""Finite adverse cases for approximate signed identities. Exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial


def tournaments(n):
    return [frozenset(t) for t in product(*[(e, e[::-1]) for e in combinations(range(n),2)])]


def cycles(n):
    for i,j,k in combinations(range(n), 3):
        yield frozenset(((i,j),(j,k),(k,i)))
        yield frozenset(((i,k),(k,j),(j,i)))


def winnerless(n, t):
    return all(any((j,i) in t for j in range(n)) for i in range(n))


def top():
    # Bare triangles vanish for this law. Each cycle with ANY one additional
    # literal can be covered by two rows and the law fails there.
    atoms = [t for t in tournaments(4) if winnerless(4,t)]
    count = {t:sum(c<=t for c in cycles(4)) for t in atoms}
    freq = Counter(count.values())
    assert freq == {1:8,2:24}
    w = {t:Q({1:2, 2:-1}[n],freq[n]) for t,n in count.items()}
    assert sum(w.values()) == 1 and sum(map(abs,w.values())) == 3
    tests = 0
    for c in cycles(4):
        assert not sum(w[t] for t in atoms if c <= t)
        triple = {i for i,j in c}
        last, = set(range(4)) - triple
        for i in triple:
            assert sum(w[t] for t in atoms if c | {(i,last)} <= t) == Q(1,8)
            assert sum(w[t] for t in atoms if c | {(last,i)} <= t) == -Q(1,8)
            tests += 2
    print("bare triangles and detected refinements",8,tests)


def row_test():
    # Two complete rows specifying the cycle fix two of three outside edges.
    # Their marginals equate neighboring atom weights up to sign. Starting at
    # an outside winner of zero weight, this forces every cycle extension zero.
    zeros = set()
    tests = 0
    for c in cycles(4):
        v = set(i for i,j in c)
        extra, = set(range(4))-v
        def build(beaten):
            return c | {(i,extra) if i in beaten else (extra,i) for i in v}
        assert not winnerless(4,build(set()))
        zeros.add(build(set()))
        for length in (1,2,3):
            for high in combinations(sorted(v),length):
                hi = build(high)
                lo = build(high[1:])
                assert lo in zeros
                obs = hi & lo
                assert c <= obs and len(obs)==5
                assert all(i in v-{high[0]} or j in v-{high[0]} for i,j in obs)
                assert {t for t in tournaments(4) if obs<=t} == {hi,lo}
                tests += 1
                zeros.add(hi)
    assert all(t in zeros for t in tournaments(4) if winnerless(4,t))
    print("two-row implications and forced winnerless atoms",tests,
          sum(winnerless(4,t) for t in zeros))


def error():
    # k=1 and m=3. Exact signed law on the two cycles, with no
    # one-row triangle to cancel. A worst-case signed error is attainable.
    atoms = tuple(cycles(3))
    assert {t for t in tournaments(3) if winnerless(3,t)} == set(atoms)
    cases = 0
    for eta in (Q(1,10**6),Q(1,3),Q(1),Q(7)):
        D = 1+eta
        weights = (1+eta/2,-eta/2)
        assert sum(weights)==1 and sum(map(abs,weights))==D
        for frac in (Q(0),Q(1,2),1-Q(1,10**8),Q(1)):
            eps = frac / D
            for signs in product((-1,1),repeat=2):
                values = [1+eps*s for s in signs]
                price = sum(w*f for w,f in zip(weights,values))
                assert price >= 1-D*eps
                if signs == (-1,1):
                    assert price == 1-D*eps
                    assert (price>0) == (frac<1)
                cases += 1
    print("signed endpoint tests", cases)


def matching():
    # Matching fixed before placement, with each comparison oriented. For
    # each a complete subset of the 2q endpoints is specified. The missed
    # matched pairs have independent fair orientations in a uniform tail.
    total = orders = 0
    for q in range(5):
        patterns = Counter(tuple(p.index(i)<p.index(i+1) for i in range(0,2*q,2))
                           for p in permutations(range(2*q)))
        assert len(patterns)==1<<q and set(patterns.values())=={factorial(2*q)//(1<<q)}
        orders += sum(patterns.values())
    for m in (3,4,7,12):
        for n in (8*m,8*m+1,17*m):
            z = Q(n,8*m)
            for q in range(7):
                counts = Counter()
                for bits in product((0,1),repeat=2*q):
                    a = sum(bits)
                    if a>m:
                        continue
                    pairs = list(zip(bits[::2],bits[1::2]))
                    if (0,1) in pairs:
                        continue
                    counts[a] += Q(comb(n-2*q,m-a), comb(n,m)*(1<<pairs.count((0,0))))
                assert sum(v*z**a for a,v in counts.items())<=Q(41,64)**q
                for k in range(1,m+1):
                    assert sum(v for a,v in counts.items() if a>k)*z**(k+1)<=1
                    total += 1
    print("tail orders and k+1 tests", orders,total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    top()
    row_test()
    error()
    matching()
