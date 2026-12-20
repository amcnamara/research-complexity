"""Composite moduli, proportional phases, exact cosets and parity controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def full(v,m):
    return (v[:3]+((-sum(v[:3]))%m,), v[3:]+((-sum(v[3:]))%m,))


def key(v,m,c):
    rows = full(v,m)
    return tuple(sum(row[z] for z in range(4) if c[z] == j)%m
                 for row in rows for j in set(c)) + tuple(
                     (a+b)%m for a,b in zip(*rows))


def translated(m):
    # Binary input. Columns are (noisy bit, fair tag). Feasible partitions
    # put equal numbers of each noisy bit in every class.
    patterns = [c for c in product(range(4),repeat=4)
                if all(t <= 1+max(c[:i],default=-1) for i,t in enumerate(c))]
    cases = 0
    for c in patterns:
        groups = defaultdict(list)
        for v in product(range(m),repeat=6):
            groups[key(v,m,c)].append(v)
        subgroup = groups[key((0,)*6,m,c)]
        rank = 4-len(set(c))
        assert len(subgroup) == m**rank
        assert all(len(g)==len(subgroup) for g in groups.values())
        for theta in product(range(m),repeat=6):
            # Restore phase with zero reference column, not row-balanced.
            a,b = theta[:3]+(0,), theta[3:]+(0,)
            equal = all((a[i]-b[i]-a[j]+b[j])%m==0
                        for i in range(4) for j in range(i) if c[i]==c[j])
            vanish = all(sum(x*y for x,y in zip(theta,h))%m == 0 for h in subgroup)
            assert equal == vanish
            cases += 1
        for target in [subgroup, list(groups.values())[-1]]:
            seen = Counter()
            for g in groups.values():
                shift = tuple((x-y)%m for x,y in zip(target[0],g[0]))
                for v in g:
                    seen[tuple((a+b)%m for a,b in zip(v,shift))] += 1
            assert seen == Counter({w: len(groups) for w in target})
    return cases


def parity(n):
    # Base observation BSC(1/4). Extra report bits t,d are iid fair.
    # Test signed characters on all inputs and their proper projections.
    checks = 0
    cells = list(product(range(2),repeat=3))
    for x in product(range(2),repeat=n):
        for idx in [0,1]:
            sums = [Counter() for _ in range(n)]
            delta = F(0)
            for z in product(cells,repeat=n):
                base = F(3**sum(a==b[0] for a,b in zip(x,z)),16**n)
                sign = (-1)**sum(b[2]+a*b[idx] for a,b in zip(x,z))
                change = sign*base/2
                delta += abs(change)
                for j in range(n):
                    sums[j][z[:j]+z[j+1:]] += change
            assert delta/2 == F(1,4)
            for projection in sums:
                assert not any(projection.values())
                checks += len(projection)
    return checks


def partitions():
    # Noisy bit plus two tags. Parity on the noisy bit splits every
    # feasible partition, whereas the first tag has a feasible split.
    def extend(prefix):
        if len(prefix)==8:
            if Counter(prefix[:4])==Counter(prefix[4:]):
                yield prefix
        else:
            for i in range(max(prefix,default=-1)+2):
                yield from extend(prefix+(i,))
    feasible = list(extend(()))
    cols = list(product(range(2),repeat=3))
    def works(k):
        return sum(all(cols[i][k]==cols[j][k] for i in range(8)
                       for j in range(i) if c[i]==c[j]) for c in feasible)
    assert works(0)==0 and works(1)>0
    return len(feasible), works(0), works(1)


if __name__ == "__main__":
    print("phase and kernel checks",sum(translated(m) for m in (2,3,4)))
    print("projection cells",sum(parity(n) for n in (1,2,3)))
    print("feasible, signal, tag", partitions())
