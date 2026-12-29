"""Integer checks for width.md. A set of coordinates is a bit mask."""
from fractions import Fraction
from itertools import accumulate
from math import ceil, comb, factorial, prod
from random import Random


def cutoff(d, s):
    H = sum(Fraction(1, j) for j in range(1, s+1))
    boxes = [ceil((d-s)/(j*H)) for j in range(1, s+1)]
    a = [1]
    for b in boxes:
        t = list(accumulate(a+[0]*(b-1)))
        a = [v-(t[i-b] if i >= b else 0) for i, v in enumerate(t)]
    z = prod(boxes)
    assert sum(a) == z and len(a)-1 <= d-s
    base = list(accumulate(a[::-1]))[::-1] + [0]*(d+1-len(a))
    delta = [base]
    for j in range(1, s+1):
        prev = delta[-1]
        nxt = [0]+[v-u for u, v in zip(prev, prev[1:])]
        assert not any(nxt[d-s+j+1:])
        assert max(map(abs,nxt))*prod(boxes[:j]) <= z*2**j
        assert max(map(abs,nxt)) <= z*factorial(j)*(2*H/(d-s))**j
        delta.append(nxt)
    return delta


def subsets(u):
    v = u
    while v:
        yield v
        v = (v-1) & u
    yield 0


def walsh(values):
    x = list(values)
    k = 1
    while k < len(x):
        for j in range(0,len(x),2*k):
            for i in range(j,j+k):
                x[i], x[i+k] = x[i]+x[i+k], x[i]-x[i+k]
        k *= 2
    return x


def verify(d, s, terms, mu, nu, dif):
    m = len(mu)
    a = list(range(m))
    wt = [i.bit_count() for i in a]
    z = dif[0][0]
    pos = [next((mask for mask,value in terms if x & mask == value), 0) for x in a]
    # Use nonempty terms, so zero denotes the points not covered.
    b = sum(nu[x] for x in a if not pos[x])
    mass = sum(nu)
    h = walsh([nu[x] if not pos[x] else 0 for x in a])
    assert sum(h[r]**2 for r in a if wt[r] <= d) <= b*mass
    p = walsh([h[r]*dif[0][wt[r]] if wt[r] <= d else 0 for r in a])
    assert sum(mu[x]*p[x] for x in a) == sum(mu)*b*z
    assert sum(mu[x]*p[x]**2 for x in a) <= sum(mu)*mass*b*z*z
    total = [0]*m
    for j in range(1,s+1):
        squares = 0
        selected = [0]*m
        for J in [i for i in a if wt[i] == j]:
            W = walsh([h[r]*dif[j][wt[r]] if wt[r] <= d and r & J == J
                       else 0 for r in a])
            squares += sum(u*w*w for u,w in zip(mu,W,strict=True))
            for x in a:
                if pos[x] & J == J:
                    selected[x] += W[x]
        rhs = sum(comb(wt[r],j)*dif[j][wt[r]]**2*h[r]**2 for r in a if wt[r] <= d)
        assert squares == sum(mu)*rhs
        assert sum(u*abs(w) for u,w in zip(mu,selected))**2 <= sum(mu)*comb(s,j)*squares
        total = [v+(-1)**(j+1)*w for v,w in zip(total,selected)]
    for x in a:
        if pos[x]:
            assert total[x] == p[x]
            # Evaluate the independent cancellation directly at a few words.
            if x % 23 == 0:
                assert sum((-1)**wt[x & r]*h[r]*dif[0][wt[r & ~pos[x]]]
                           for r in a if wt[r & ~pos[x]] <= d) == 0
    return Fraction(sum(mu[x] for x in a if pos[x]), sum(mu)) + Fraction(b,mass)-1


def main():
    rng = Random(20261229)
    cases = words = unequal = 0
    for d,s in [(2,1),(3,1),(3,2),(4,2),(4,3)]:
        n = 2*d+1
        m = 1 << n
        masks = [r for r in range(m) if 1 <= r.bit_count() <= s]
        # Pure even and odd parity, and two nonuniform mixtures.
        laws = [[u if x.bit_count()%2 else v for x in range(m)]
                for u,v in [(1,0),(0,1),(1,3),(4,1)]]
        for law in laws:
            assert not any(walsh(law)[1:-1])
        dif = cutoff(d,s)
        # Full-rank parity examples and random overlapping conjunctions.
        tests = [[(1 << i, 1 << i) for i in range(n)]]
        for _ in range(16):
            tests.append([(a, rng.randrange(m) & a)
                          for a in rng.choices(masks,k=rng.randrange(2,2*n))])
        for terms in tests:
            for i in [0,1,2,3]:
                gap = verify(d,s,terms,laws[i],laws[i^1],dif)
                cases += 1
                words += m
                unequal += bool(gap)
    for s in range(1,23):
        for d in (s+1, 2*s, 4*s+3, 1000+s):
            dif = cutoff(d,s)
            for r in range(d+1):
                for t in range(min(s,r)+1):
                    assert dif[0][r-t] == sum((-1)**j*comb(t,j)*dif[j][r] for j in range(t+1))
    print(f"paired tests={cases} words={words} nonzero gaps={unequal} cutoff cases={22*4}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
