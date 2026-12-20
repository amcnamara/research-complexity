"""Exact rank truncation and a positive two-label incidence control."""
from fractions import Fraction as F
from itertools import product


def mass(j,a,b):
    # Given j, the selected bit has P(0)=3/4, the other is fair.
    return F(3 if (a,b)[j]==0 else 1,8)


def one(j):
    out = {}
    for a,b in product((0,1),repeat=2):
        p = mass(j,a,b)
        posterior = p/(mass(0,a,b)+mass(1,a,b))
        out[posterior] = out.get(posterior,0)+p
    return out


def tails():
    assert one(0) == one(1) == {F(1,2):F(1,2),F(3,4):F(3,8),F(1,4):F(1,8)}
    for k in (1,2,4,8):
        n = 2**k
        # Mixed observations occur with probability 1/2 independently.
        # Given m such observations the remaining k-m posterior bits are fair.
        mean = csum = bound = 0
        for pattern in product((0,1),repeat=k):
            post = [F(1)]
            for mixed in pattern:
                p = F(3,4) if mixed else F(1,2)
                post = [u*w for u in (p,1-p) for w in post]
            post.sort(reverse=True)
            mean += sum(i*p for i,p in enumerate(post,1))/n
            csum += sum(sum(post[i:]) for i in range(1,n))/n
            # Bound on the probability in the top list with tiny posterior.
            m = min(7,n)
            tol = F(1,n)
            bound += sum(x for x in post[:m] if x <= tol)/n
        assert mean == 1+csum and bound <= F(min(7,n),n)
        print("groups, labels, mean rank",k,n,mean)


def union():
    # For a fixed test exterior sample a different support pattern in each
    # letter. A common prefix length in weighted cost need not give equal size.
    cases = holes = 0
    for n in (7,23,61):
        cost = [F(1,1+j%4) for j in range(n)]
        for M in range(1,8):
            keep = set()
            for t in range(8):
                w = [F(((j+4*t)**2+2*t+1)%11) for j in range(n)]
                holes += w.count(0)
                value = 0
                for j in sorted(range(n),key=lambda j:-w[j]/cost[j]):
                    if not w[j] or value+cost[j]>M:
                        break
                    keep.add(j)
                    value += cost[j]
            assert sum(cost[j] for j in keep)<=8*M
            u = [F((j+3*M)%7-3,4) for j in keep]
            # Rational weighted Cauchy with arbitrary signed summands.
            assert sum(u)**2 <= 8*M * sum(x*x/cost[j] for x,j in zip(u,keep))
            cases += 1
    return cases,holes


if __name__=='__main__':
    tails()
    print("unions, null incidences",union())
