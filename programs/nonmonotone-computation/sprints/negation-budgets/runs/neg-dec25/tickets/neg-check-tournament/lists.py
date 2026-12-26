"""Exact small counterchecks for the static-list and restriction hypotheses."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


def answers(n):
    for i in range(n):
        yield frozenset((i,j) for j in range(n) if j != i)
    for i,j,k in combinations(range(n), 3):
        yield frozenset(((i,j),(j,k),(k,i)))
        yield frozenset(((j,i),(k,j),(i,k)))


def cube(n):
    return [frozenset(x) for x in product(*[(e, e[::-1])
                                            for e in combinations(range(n), 2)])]


def identity(n, rows, raw):
    # Inclusion-exclusion over all mutually consistent bare answer events.
    sets = set()
    for t in rows:
        present = [c for c in raw if c <= t]
        assert present
        for a in range(1, len(present)+1):
            sets.update(combinations(present, a))
    terms = Counter()
    for group in sets:
        terms[frozenset.union(*group)] += (-1)**(len(group)+1)
    terms = {c:w for c,w in terms.items() if w}
    assert all(sum(w for c,w in terms.items() if c <= t) == 1 for t in rows)
    assert all(any(c <= d for c in raw) for d in terms)
    return terms


def perturb(base, star, power):
    # Real-coefficient model includes this rational cancellation, across
    # refinements of the same star. Merge identical indicator columns.
    ans = Counter(base)
    z = Q(1 << power, 3)
    ans[star] += z
    ans[star | {(1,2)}] -= z
    ans[star | {(2,1)}] -= z
    return {c:w for c,w in ans.items() if w}


def four_law():
    # Total signed weights +2 and -1 on the winner-free types.
    raw = list(answers(4))
    classes = {1:[], 2:[]}
    for x in cube(4):
        if not any(s <= x for s in raw[:4]):
            classes[sum(c <= x for c in raw[4:])].append(x)
    nu = {x:Q(w, len(classes[i])) for i,w in ((1,2),(2,-1)) for x in classes[i]}
    def val(c):
        return sum(p for x,p in nu.items() if c <= x)
    assert val(frozenset()) == 1
    assert all(val(c) == 0 for c in raw)
    assert val(raw[4] | {(0,3)}) == Q(1,8)
    assert val(raw[4] | {(3,0)}) == -Q(1,8)
    return nu


def restrict(n, terms, nu):
    # A nonzero value from the SAME law must survive at each placement.
    checks = 0
    for block in combinations(range(n), 4):
        outside = set(range(n)) - set(block)
        for tail in permutations(outside):
            fixed = frozenset(product(block, tail)) | frozenset(combinations(tail, 2))
            measure = {fixed | {(block[i],block[j]) for i,j in x}:p for x,p in nu.items()}
            total = 0
            for col,w in terms.items():
                value = sum(p for x,p in measure.items() if col <= x)
                if not value:
                    continue
                assert fixed & {(b,a) for a,b in col} == set()
                inner = frozenset((block.index(i),block.index(j))
                                  for i,j in col if i in block and j in block)
                assert any(c <= inner for c in list(answers(4))[4:])
                assert len(inner) >= 4
                used = set()
                for i,j in sorted(col):
                    if i not in used and j not in used:
                        used.update([i,j])
                assert len(used.intersection(block)) >= 2
                total += w * value
            assert total == 1
            checks += 1
    return checks


def lists():
    nu = four_law()
    placements = 0
    for n in (3,4,5):
        rows = cube(n)
        raw = list(answers(n))
        orders = [frozenset(combinations(p, 2)) for p in permutations(range(n))]
        assert all(sum(c <= t for t in orders) == (factorial(n-1) if i < n else 0)
                   for i,c in enumerate(raw))
        base = identity(n, rows, raw)
        price = []
        for power in (7,257):
            alt = perturb(base, raw[0], power)
            assert all(sum(w for c,w in alt.items() if c <= t) == 1 for t in rows)
            price.append((len(alt),sum(map(abs,alt.values()))))
            placements += restrict(n, alt, nu)
        assert price[0][0] == price[1][0] and price[1][1] > (1 << 240)*price[0][1]
        print("n, base support, perturbed support", n,len(base),price[0][0])
    print("four-label restrictions", placements)


def order_check():
    # Check all 2^q orientation patterns on matched edges in a uniform tail.
    total = 0
    for q in range(5):
        patterns = Counter()
        for seq in permutations(range(2*q)):
            patterns[tuple(seq.index(i) < seq.index(i+1) for i in range(0,2*q,2))] += 1
        assert len(patterns) == (1 << q) and len(set(patterns.values())) == 1
        total += sum(patterns.values())
    print("tail orders", total)


def sampling():
    # Cells specify 00, 10, 01, 11 (winner membership first). Count placements
    # exactly by multiplicity and the choice among unmatched vertices.
    checks = bounds = 0
    for n,m in ((8,1),(16,2),(32,4),(33,4),(64,4),(64,7),(128,8),(257,12)):
        r = Q(n,8*m)
        for q in range(min(n//2,32)+1):
            den = comb(n,m)
            ways = 0
            masses = Counter()
            for both in range(min(q,m//2)+1):
                for single in range(min(q-both,m-2*both)+1):
                    h = 2*both+single
                    rest = q-both-single
                    fixed = comb(q,both)*comb(q-both,single)*comb(n-2*q,m-h)
                    ways += fixed * (1 << single)
                    # Exactly one placement of each single endpoint survives.
                    masses[h] += Q(fixed, den*(1 << rest))
            assert ways == den
            assert sum(v*r**h for h,v in masses.items()) <= Q(41,64)**q
            for k in range(m+2):
                assert sum(v for h,v in masses.items() if h >= k)*r**k <= 1
                bounds += 1
            checks += 1
    print("block and matching sizes, support tail bounds",checks,bounds)


def rounding():
    # L integral here. floor(L/2 - 4 sqrt L) computed without floating point.
    seen = 0
    for L in list(range(256,1025)) + [2**a+j for a in range(11,26) for j in (-1,0,1)]:
        k = (L-isqrt(64*L-1)-1)//2
        assert 0 <= L-2*k and (L-2*k)**2 >= 64*L > (L-2*k-2)**2
        R = isqrt(k-1)+1
        K = k+k//R
        d = K+(2*K).bit_length()
        assert L-2*d >= 0 and (L-2*d)**2 >= 4*L
        assert (L-2*k)**2 <= 100*L and L-d-3 >= (L+1)//2
        seen += 1
    print("integral logarithms",seen)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    lists()
    order_check()
    sampling()
    rounding()
