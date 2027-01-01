"""Exact physical and slack controls for packing.md, using cells.py locally."""
from collections import Counter
from itertools import accumulate, combinations_with_replacement, product
from cells import edges, indices, trade, constant, weight, choose, chain, attach, reading, spike


def mixed_chain():
    # Every step consumes a different odd output type and adds fresh labels.
    t = constant(0)
    steps = []
    old = Counter({t: 1, (0, 1, 0): 1})
    for i, mask in enumerate(((1,0,0),(0,1,0),(0,0,1),(1,1,1))*2, 2):
        v = constant(i)
        P, Q = trade(t, v)
        steps.append((P, Q, i))
        old.update(P[1:])
        t = choose(t, v, mask)
    gains = [sum(map(weight, P))-sum(map(weight, Q)) for P, Q, _ in steps]
    assert min(gains) < 0 < max(gains)
    peak = max(accumulate(gains, initial=0))
    assert peak > sum(gains)
    den = 6
    original = Counter({a: den*w for a, w in old.items()})
    def price(law):
        obs = Counter()
        for a, w in law.items():
            for e in edges(a):
                obs[e] += w
        return +obs
    W = price(original)
    total = best = 0
    for rev in combinations_with_replacement(range(den+1), len(steps)):
        law = original.copy()
        for (P, Q, _), z in zip(steps, reversed(rev)):
            for a, b in zip(P, Q):
                law[a] -= z
                law[b] += z
            assert min(law.values()) >= 0
        assert price(law) == W
        drop = sum(weight(a)*(original[a]-law[a]) for a in law)
        assert drop == sum(g*z for g, z in zip(gains, reversed(rev)))
        assert drop <= den*peak
        best = max(best, drop)
        for (P, Q, i), z in zip(reversed(steps), rev):
            assert all(law[a] == den-z for a in P[1:])
            assert all(law[a] == z for a in Q)
            for a in P[1:]+Q:
                law.pop(a)
            assert all(i not in a for a in law)
            law[P[0]] += z
        assert +law == Counter({constant(0): den, (0,1,0): den})
        total += 1
    assert best == den*peak
    return total, gains, peak


def blocks():
    # Three digit vectors of norm one in base 4.
    A = (1, 4, 16)
    d, k = 16, 2
    u = 3*d*k
    ts, all_edges = set(), set()
    for x in range(d):
        for a in A:
            batch = set(product(*(range(k*j, k*j+k) for j in (x,x+a,x+2*a))))
            new = {e for t in batch for e in edges(t)}
            assert not (new & all_edges)
            ts.update(batch)
            all_edges.update(new)
    assert all(all(e in all_edges for e in edges(t)) == (t in ts)
               for t in product(range(u), repeat=3))
    hits = Counter(tuple(int(a != b) for a, b in zip(s, t)) for s in ts for t in ts if s != t)
    assert len(hits) == 7
    for mask, value in hits.items():
        # There are u choices for the first entry of a bank and
        # u-1 for a second distinct one, with no rounding.
        eligible = u**3 * (u-1)**sum(mask)
        assert value * u**2 <= eligible * (2*k)**2
    return u**3, len(ts), sum(hits.values()), len(hits)


def fixture(length):
    width = 4+2*length
    rows = list(product((2, 3), repeat=3))
    result = []
    for bits in product((0,1), repeat=6):
        col = {(i,j): j if j < 2 else bits[2*i+j-2] for i in range(3) for j in range(4)}
        q = {(i,a,j,b): length*(1-2*int(col[i,a] == col[j,b]))
             for i,j in indices for a,b in product(range(4), repeat=2)}
        for a,b in product(range(4), repeat=2):
            q[0,a,1,b] -= length
        remaining, J = 4*length, []
        for t,v,out,g in chain(length):
            P,Q = trade(t,v)
            vals = {a: 4*spike(a) for a in P+Q}
            vals[t] -= remaining
            remaining -= 4*g
            vals[out] -= remaining
            attach(q,t,v,vals)
            J.extend(P[1:])
        cap = 1+2*max(map(abs,q.values()))
        for t in product(range(width), repeat=3):
            for e in edges(t):
                q.setdefault(e, -cap)
            assert reading(q,t) <= 4*spike(t)
        # Background + t0 + a mixed atom. Full conversion witnesses the upper bound.
        law = J+[constant(0),(0,0,1)]
        assert sum(reading(q,t) for t in law) == 0 == sum(4*spike(t) for t in law)-4*length
        U = tuple(int(len({col[i,t[i]] for i in range(3)}) == 1) for t in rows)
        result.append((q, law, U))
    return result


def together():
    # Blocks have different gains, and share all eight labels of the first bank
    # of the smaller block. Their other two banks use disjoint physical labels.
    a, b = fixture(2), fixture(3)
    rows = list(product((2,3),repeat=3))
    def other(t):
        return (t[0],t[1]+8,t[2]+8)
    def shift(e):
        i,x,j,y = e
        return (i,x+8*int(i>0),j,y+8)
    count = conflicts = 0
    for (q,law,U),(r,nu,V) in product(a,b):
        both = q | {shift(e): val for e,val in r.items()}
        assert len(both) == len(q)+len(r)
        assert sum(reading(both,t) for t in law + list(map(other,nu))) == 0
        for t,u,v in zip(rows,U,V):
            assert reading(both,t) == -8*u
            assert reading(both,other(t)) == -12*v
            count += 2
            conflicts += (u != v)
    return count, conflicts


if __name__ == "__main__":
    print("chains, gains, peak:", *mixed_chain())
    print("all triples, retained, ordered pairs, orbits:", *blocks())
    print("column entries, disagreeing row pairs:", *together())
