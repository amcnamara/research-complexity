"""Finite controls for the absolute restricted masses. No floating point."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tickets' / 'ge-order-peak'))
from gaps import split, ordinary
from polarize import direct_terms, diff, evaluate


def step(prev, t, b, m):
    # Unlike the power-of-two grid, the first gap may have size b-1.
    terms = [split(prev, i, b) for i in range(1, t+1)]
    out = {}
    for a in set().union(*terms):
        prescriptions = {row.get(a, 0) for i,row in enumerate(terms, 1) if a[i] < b}
        assert len(prescriptions) == 1 and a[0] >= b-1 and sum(a) == m-t
        out[a] = prescriptions.pop()
    return out


def check(prev, law, t, b, m):
    assert sum(law.values()) == comb(m,t)
    assert all(ranks[0] >= b-1 for ranks in law)
    count = 0
    for ranks in combinations(range(m), t-1):
        sides = (-1,) + ranks + (m,)
        for i, (x, y) in enumerate(zip(sides, sides[1:])):
            for j in range(b):
                assert not sum((law.get(ranks[:i]+(u,)+ranks[i:], 0)-prev.get(ranks, 0))
                               * u**j for u in range(x+1, y))
                count += 1
    return count


def normalized(m, a, value):
    return Fraction(value * prod(factorial(i) for i in a), factorial(m))


def tensors():
    coeffs = moments = profiles = 0
    for k in range(1, 5):
        m = 2**(k+1)-1
        q = {(m,): 1}
        old = {(): 1}
        for t in range(1, k+1):
            b = 2**(k+1-t)
            prev, q = q, step(q, t, b, m)
            for a, val in q.items():
                assert a[0] >= b-1
                value = normalized(m, a, val)
                assert abs(value) <= 2**t
                for i in range(1, t+1):
                    if a[i] >= b:
                        continue
                    left = a[:i-1]+(a[i-1]+a[i]+1,)+a[i+1:]
                    x = normalized(m, left, prev.get(left, 0))
                    if i < t:
                        right = a[:i]+(a[i]+a[i+1]+1,)+a[i+2:]
                        x -= normalized(m, right, prev.get(right, 0))
                    assert (a[i]+1)*value == x
                    coeffs += 1
            if m <= 15:
                law = ordinary(q)
                moments += check(old, law, t, b, m)
                old = law
            if m == 7:
                direct = direct_terms(m, t, law)
                # Independent evaluation for every assignment of difference
                # basis vectors, including decreasing and alternating signs.
                p = m-t
                for word in product(range(t+1), repeat=p):
                    a = tuple(word.count(j) for j in range(t+1))
                    vs = [tuple(int(j >= u) for j in range(t+1)) for u in word]
                    num = evaluate(direct, vs)
                    assert Fraction(num, factorial(m)) == normalized(m, a, q.get(a, 0))
                    profiles += 1
                for v in product((-1, 0, 1), repeat=t+1):
                    for j in range(p+1):
                        vs = [v]*j + [(1,) + (0,)*t]*(p-j)
                        bound = 2**t * prod(sum(map(abs, diff(z))) for z in vs)
                        assert abs(evaluate(direct, vs)) <= factorial(m)*bound
                        profiles += 1
                if t == 1:
                    # One descent. Replacing variation by the last value fails.
                    assert law[(6,)] == -14
    print("coefficient equations, insertion moments, profiles", coeffs, moments, profiles)


def placements():
    # Exhaust all partial orientations on four labelled vertices. The block
    # has three vertices. Check forced sets, the bound on tails of internal
    # arrows, for each permitted block and tail.
    vertices = set(range(4))
    edges = list(combinations(sorted(vertices), 2))
    passed = forced = 0
    for signs in product((-1, 0, 1), repeat=len(edges)):
        graph = {(a,b) if s > 0 else (b,a) for (a,b), s in zip(edges, signs) if s}
        ends = set()
        for e in sorted(graph):
            if ends.isdisjoint(e):
                ends.update(e)
        for out in vertices:
            if any(i == out for i,j in graph):
                continue
            block = vertices - {out}
            s = block & ends
            j = {i for i,y in graph if i not in ends and y in s}
            assert j <= block
            internal = {(x,y) for x,y in graph if y in block}
            assert {x for x,y in internal} <= s | j
            assert all(x in s or y in s for x,y in internal)
            forced += bool(j)
            passed += 1
    print("compatible blocks, nonempty forced sets", passed, forced)


def charges():
    # Bound both prices even if each exact hit-set probability is replaced by
    # p^a. Check the whole binomial tail, including a>q.
    cases = 0
    for n in [30, 31, 71, 150, 300]:
        for m in [3, 7, 15]:
            if 10*m > n:
                continue
            p = Fraction(m, n)
            for q in range(1, n//2+1):
                for w in (1, 2):
                    total = Fraction()
                    for r in range(2*q, 0, -1):
                        total += comb(2*q, r)*(2*w*p)**r/2**q
                        assert total <= (5*w*p)**r*Fraction(49,50)**q
                        cases += 1
    print("binomial tail comparisons", cases)


if __name__ == '__main__':
    tensors()
    placements()
    charges()
