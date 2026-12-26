"""Finite checks of triple projections and resampling for the incidence bound."""
from itertools import combinations, combinations_with_replacement
from math import prod
from collections import Counter


def bits(n):
    return [1 << j for j in range(n)]


def maps(n):
    xs = range(1 << n)
    return [tuple(h >> x & 1 for x in xs)
            for h in range(2, (1 << len(xs))-1, 2)
            if all((h >> x & 1) <= (h >> (x | b) & 1)
                   for x in xs for b in bits(n) if not x & b)]


def triples():
    hs = maps(3)
    assert len(hs) == 18
    xs = range(8)
    events = {(h, b): {x for x in xs if h[x] != h[x ^ b]}
              for h in hs for b in bits(3)}
    uses = {h: sum(b for b in bits(3) if events[h,b]) for h in hs}
    vectors = comparisons = families = 0
    for f in combinations_with_replacement(hs, 6):
        if any(sum(h[x] for h in f) != 2*x.bit_count() for x in xs):
            continue
        vectors += 1
        for b in bits(3):
            assert all(sum(x in events[h,b] for h in f) == 2 for x in xs)
            lam = max(sum(bool(uses[h] & i and uses[h] & b) for h in f)
                      for i in bits(3) if i != b)
            for threshold in sorted({len(events[h,b]) for h in f} - {0}):
                families += 1
                active = [j for j,h in enumerate(f) if len(events[h,b]) >= threshold]
                shared = {j: [] for j in active}
                for group in combinations(active,3):
                    comparisons += 1
                    projected = []
                    for j in group:
                        u,v = [uses[f[e]] for e in group if e != j]
                        mask = uses[f[j]] & (u | v) & ~b
                        shared[j].append(mask)
                        allowed = {x & mask for x in events[f[j],b]}
                        projected.append({x for x in xs if x & mask in allowed})
                    assert not set.intersection(*projected)
                    assert 3*min(map(len,projected)) <= 2*len(xs)
                for j in active:
                    # Exponentiate relative entropy times |event| to get
                    # 2^(|mask|*|event|) prod_a count(a)^count(a) / |event|^|event|.
                    e = events[f[j],b]
                    s = len(e)
                    copies = max(sum(bool(i & mask) for mask in shared[j]) for i in bits(3))
                    assert copies <= lam*len(active)
                    top = 1
                    for mask in shared[j]:
                        hist = Counter(x & mask for x in e)
                        top *= (1 << (mask.bit_count()*s))*prod(a**a for a in hist.values())
                    assert top*s**(copies*s) <= 8**(copies*s)*s**(len(shared[j])*s)
    assert vectors == 92
    return vectors, families, comparisons


def approximation():
    hs = maps(4)
    assert len(hs) == 166
    xs = range(16)
    checks = 0
    for h in hs:
        inf = {i: sum(h[x] != h[x ^ i] for x in xs) for i in bits(4)}
        for mask in xs:
            err = [sum(h[x] != h[(x & mask) | (y & ~mask)] for x in xs) for y in xs]
            omitted = sum(inf[i] for i in bits(4) if not mask & i)
            assert min(err)*16 <= sum(err) <= 8*omitted
            kept = sum(inf.values())-omitted
            assert kept**2 <= 4*mask.bit_count()*16*(16-sum(h))
            checks += 1
    return checks


if __name__ == "__main__":
    print("maps, significant families, triples", triples())
    print("function and retained-set pairs", approximation())
