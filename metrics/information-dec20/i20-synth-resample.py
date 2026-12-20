"""Exact finite overlap sampling and two obstruction controls."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

rng = Random(20261220)


def dist(n):
    v = [rng.randrange(5) for i in range(n)]
    v[0] += 1
    return [F(x,sum(v)) for x in v]


def mix(p, rows):
    return [sum(w*y for w,y in zip(p,c)) for c in zip(*rows)]


def common(t,r):
    return sum(min(x,y) for x,y in zip(t,r))


def trial(L,k):
    p = dist(3)
    rows = [dist(5) for _ in p]
    t = dist(5)
    mu = mix(p,rows)
    nu = [min(x,y) for x,y in zip(t,mu)]
    r = [[min(L,x/y)*z if y else F(0) for x,y,z in zip(row,mu,nu)]
         for row in rows]
    mean = mix(p,r)
    tau = sum(nu)-sum(mean)
    assert tau >= 0
    loss = fluctuation = F(0)
    for J in product(range(len(p)),repeat=k):
        weight = F(1)
        for j in J:
            weight *= p[j]
        draws = [F(1,k)]*k
        sample = mix(draws,[rows[j] for j in J])
        retained = mix(draws,[r[j] for j in J])
        assert all(x<=y for x,y in zip(retained,sample))
        loss += weight*(sum(nu)-common(t,sample))
        fluctuation += weight*sum(max(x-y,0) for x,y in zip(mean,retained))
    assert loss <= tau+fluctuation
    assert 4*k*fluctuation**2 <= L*sum(nu)**2


if __name__ == "__main__":
    for _ in range(8):
        for k,L in product(range(1,5),[F(1),F(3,2),F(4)]):
            trial(L,k)
    print("96 finite expected overlap bounds, all exact")
    # All retained channels fail together on one state type.
    m, size, s = 20, 2, F(39,40)
    sets = list(combinations(range(m),size))
    def ok(j,T):
        return F(1,2) if j in T else s
    probs = {b:sum(ok(j,sets[0])*ok(j,b) for j in range(m))/m for b in sets}
    assert min(probs.values()) >= F(3,5)
    assert all(all(ok(j,T)==F(1,2) for j in T) for T in sets)
    print(len(sets), "types, minimum full-lottery success",min(probs.values()))
    # Unseen-coordinate guesses: a deterministic bit from both known entries
    # and both second-site entries cannot beat 1/2 on an unused fair bit.
    words = list(product((0,1),repeat=3))
    for mask in range(1<<16):
        def guess(x,y):
            return (mask >> (8*x[0]+4*x[1]+2*y[0]+y[1]))&1
        assert sum(guess(x,y)==x[2] for x,y in product(words,repeat=2)) == 32
    print("65536 unseen-coordinate guesses")
