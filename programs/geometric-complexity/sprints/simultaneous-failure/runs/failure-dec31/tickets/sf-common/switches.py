"""Finite accounting checks for the common set of histories and the bank test."""
from itertools import combinations, combinations_with_replacement, permutations, product
from fractions import Fraction as Q


def deletion():
    # Enumerate every chronological order of deleting three positions and
    # three histories. Each row removal charges only the surviving histories.
    tested = 0
    for bits in range(1 << 9):
        payment = [[(bits >> (3*i+h)) & 1 for h in range(3)] for i in range(3)]
        for order in permutations(range(6)):
            live = {0,1,2}
            charged, lost = 0, [0]*3
            snapshots = {}
            for event in order:
                if event < 3:
                    for h in live:
                        amount = payment[event][h]
                        lost[h] += amount
                        charged += amount
                else:
                    h = event-3
                    live.remove(h)
                    snapshots[h] = lost[h]
            assert sum(snapshots.values()) == charged
            for threshold in (1,2,3):
                assert threshold * sum(v >= threshold for v in snapshots.values()) <= charged
            tested += 1
    print("deletion orders",tested)


def intervals():
    # Consecutive equal patterns form classes. Disjoint intervals may share
    # an endpoint. For every combination of classes count crossings directly.
    total = 0
    for n in range(2,8):
        choices = list(combinations(range(n),2))
        families = [()]
        for pair in choices:
            families += [a + (pair,) for a in families if not a or a[-1][1] <= pair[0]]
        for labels in combinations_with_replacement(range(4),n):
            for family in families:
                across = [l for l,r in family if labels[l] != labels[r]]
                assert len(across) <= len(set(labels))-1
                total += 1
    print("class boundary tests",total)


def threshold():
    count = 0
    for theta in (4,8,16,32):
        for v in range(theta,2*theta+1):
            for tiny in range(theta//4+1):
                retained = v-tiny
                for u in range(theta//2+1):
                    exc = max(0,retained-Q(theta,2))
                    assert v <= 4*exc
                    assert retained <= u + max(0,retained-u)
                    count += 1
    for x,y,mu in product(range(4),repeat=3):
        if (x==0)==(y==0) and mu*x==0:
            assert mu*y==0
    print("threshold tests",count)


if __name__ == "__main__":
    deletion()
    intervals()
    threshold()
