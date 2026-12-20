"""Adverse signed depth profiles, forcing paths and jumping prefix queries."""
from fractions import Fraction as F
from itertools import product
from math import log, prod


def haar(profile):
    # Two disjoint signs at each depth. One active path.
    n = len(profile)
    mass = sum(map(abs, profile))
    if not mass:
        return
    table = [[max(s*x, 0) for x in profile] for s in (-1, 1)]
    entropy = lambda xs, d: sum(x/mass*log(d*x/mass) for x in xs if x)
    start = entropy(table[0]+table[1], 2*n)
    assert start <= log(2*n*sum(x*x for x in profile)/mass**2)+1e-12
    used = 0
    while n > 1:
        halves = [[(row[i], row[i+1]) for i in range(0, n, 2)] for row in table]
        difference = sum(abs((a-b)-(c-d)) for (a,b),(c,d) in zip(*halves))
        charge = sum((a-b)**2/(a+b) for row in halves for a,b in row if a+b)
        assert difference**2 <= mass*charge+1e-10
        used += charge/(4*mass)
        n //= 2
        table = [[a+b for a,b in row] for row in halves]
        assert used+entropy(table[0]+table[1], 2*n) <= start+1e-12


def forcing(centers):
    # Arbitrary baseline path probabilities chosen independently of forcing.
    total = error = F(0)
    jitter = [x+F((-1)**j, 64) for j,x in enumerate(centers)]
    for hit in product([0, 1], repeat=len(centers)):
        weight = prod(x if h else 1-x for x,h in zip(centers,hit))
        score = noisy = F(0)
        L = F(1)
        for x,y,h in zip(centers,jitter,hit):
            score += L*(h-x)/x
            noisy += L*(h-x)/y
            L *= h/x
        assert score == L-1
        total += weight*L
        error += weight*abs(noisy-score)
    assert total == 1
    assert error <= 8*sum(abs(x-y) for x,y in zip(centers,jitter))


def jump(tags, tape):
    # Jump to a leaf, ask a sibling, recurse to unrelated subtrees.
    address = (11*tape+7) % 16
    entered = set()
    for j in range(3):
        entered.add(address//2)
        address = (address*(3+j)+tape+tags[address]*5+j+1) % 16
    return entered


def adaptive():
    # For each fixed outside table, all four inside tables give identical
    # first-entry indicators, even though other entry events can change.
    N = 0
    varied = 0
    for outside in product((0,1), repeat=5):
        for tape in range(16):
            for node in range(8):
                seen = []
                for inside in product((0,1), repeat=2):
                    table = [outside[k%5] for k in range(16)]
                    table[2*node:2*node+2] = inside
                    seen.append(jump(table, tape))
                assert len({node in s for s in seen}) == 1
                assert all(len(s) <= 3 for s in seen)
                varied += any(s != seen[0] for s in seen)
                N += 1
    assert varied > 0
    return N, varied


if __name__ == "__main__":
    for data in product([-1,0,1], repeat=8):
        haar(data)
    for n in (128, 1024, 4096):
        haar([0]*(n-2)+[n*n, -n*n])
        haar([(-1)**i*(i+1) for i in range(n)])
    for centers in product([F(1,4), F(1,2), F(3,4)], repeat=5):
        forcing(centers)
    print("signed profiles", 3**8+6, "forced paths", 3**5 * 2**5)
    print("adaptive own-entry / other entry changes", *adaptive())
