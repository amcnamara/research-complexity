"""Exact skew-node and adaptive serial transcript controls. No simulation oracle."""
from fractions import Fraction as F
from itertools import product


def skew():
    # Eight digits. First four retained nodes split off a large final leaf.
    # Their remaining mass is heavy, light, tiny positive and zero, respectively.
    p = {(i, 7): F(1, 100) for i in range(4)}
    for digit in range(7):
        p[0, digit] = F(9, 5000)
    p[1, 6] = F(1, 1000)
    p[2, 6] = F(1, 10**18)
    p[4, 0] = 1 - sum(p.values())
    assert p[4, 0] > F(9, 10)
    # Node 4 has its own retained child 0, yet qualifies in every wrong list.
    exits = [sum((v for (x,d),v in p.items() if x == u and d < 7), F(0))
             for u in range(4)]
    assert exits[0] > F(1, 100) > exits[1] > exits[2] > exits[3] == 0
    # Condition on the tag of node 4 being zero. Remaining tags are iid.
    tags = list(product(range(4), repeat=4))
    reuse = fresh = F(0)
    for old in tags:
        chosen = min(range(4), key=old.__getitem__)
        reuse += int(old[chosen] == 0)
        fresh += sum(int(new[chosen] == 0) for new in tags) / F(len(tags))
    reuse /= len(tags)
    fresh /= len(tags)
    assert reuse == 1-F(3, 4)**4 and fresh == F(1, 4)
    return reuse, fresh


def serial(d):
    # Locations 1..d, then null d+1. Use two adaptive broadcasts.
    h = sum(F(1, k) for k in range(1, d+1))
    letters = range(1,d+2)
    def law(i, left):
        q = {x:F(1,abs(x-i))/h if (x < i if left else i < x <= d)
             else F(0) for x in letters}
        q[d+1] = 1-sum(q.values())
        assert q[d+1] >= 0
        return q
    def channel(y, prefix, x):
        cut = [d//2, 1, d//3, d-1][sum((1 << j)*b for j,b in enumerate(prefix))]
        return F(3 + int(y == int(x <= cut)), 7)
    cases = 0
    for i in range((d+1)//2+1,d+1):
        left, right = law(i, True), law(i, False)
        assert sum(left[x] for x in range(1,i+1)) > F(55,100)
        assert sum(right[x] for x in range(1,i+1)) == 0
        paths = {():(F(1),F(1))}
        for t in range(3):
            out = {}
            for prefix, (u,v) in paths.items():
                for y in (0,1):
                    q = {x:channel(y,prefix,x) for x in letters}
                    a,b = (sum(q[x]*p[x] for x in letters) for p in (left,right))
                    null = q[d+1]
                    signed = sum((q[x]-null)/(i-x) for x in range(1,d+1) if x!=i)
                    assert h*(a-b) == signed
                    assert (a-b)**2/b <= 2*signed**2/(null*h**2)
                    out[prefix+(y,)] = u*a, v*b
                    cases += 1
            assert all(sum(marginal)==1 for marginal in zip(*out.values()))
            paths = out
    return cases


if __name__ == "__main__":
    print("reuse vs fresh", *skew())
    print("adaptive branch checks", sum(serial(d) for d in (8,9,16,31)))
