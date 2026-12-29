"""Small structural checks of projection and terminal representative rules."""
from itertools import combinations, product


def local():
    count = 0
    exceptions = 0
    for d in range(1, 4):
        V = set(range(1 << d))

        def parity(x, a):
            return (x & a).bit_count() & 1

        def slopes(A):
            return {a for a in V if a and len({parity(x, a) for x in A}) == 1}

        for mask in range(1, 1 << len(V)):
            A = {x for x in V if mask >> x & 1}
            S = slopes(A)
            small = {a for a in S if a.bit_count() <= 2}
            z = min(A)
            hull = set()
            for k in range(1, len(A)+1, 2):
                for t in combinations(A, k):
                    b = 0
                    for x in t:
                        b ^= x
                    hull.add(b)
            if small:
                assert hull == {x for x in V if not any(parity(x ^ z, a) for a in small)}
                for x in A:
                    if len(A) > 1:
                        assert small <= slopes(A-{x})
            else:
                exceptions += 1
            count += 1
    return count, exceptions


def representatives():
    count = conflicting = 0
    nodes = list(range(4))
    doubled = range(8)
    possible = list(combinations(nodes, 2))
    for signs in product((-1, 0, 1), repeat=len(possible)):
        # An absent link or one of the two available parities.
        sets = [{x} for x in doubled]
        for (x, y), p in zip(possible, signs):
            if p >= 0:
                for i in (0, 1):
                    C = sets[2*x+i] | sets[2*y+(i ^ p)]
                    for v in C:
                        sets[v] = C
        if any(x ^ 1 in sets[x] for x in doubled):
            conflicting += 1
            continue
        for t in range(1, 16, 2):
            terms = {x for x in doubled if t >> (x//2) & 1}
            marks = {x for x in terms if all(y not in sets[x] for y in terms if y < x)}
            for x in terms:
                a = [i for i in marks if all(j not in sets[x] for j in marks-{i})]
                assert a == [min(terms & sets[x])]
                assert a[0] ^ 1 == min(terms & sets[x ^ 1])
            count += 1
    return count, conflicting


if __name__ == "__main__":
    print("nonempty lists, exceptions", *local())
    print("terminal configurations, rejected signed graphs", *representatives())
