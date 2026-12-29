"""Small exhaustive score, veto and consistency controls."""
from itertools import product
from math import comb


def strips():
    count = 0
    for w in range(1, 13):
        for h, l in product(range(32), repeat=2):
            score = w*h + l
            a = score - score % w
            for z in range(2):
                if h >= z:
                    assert (w*(h-z) + l >= a) == (z == 0)
                assert (score + w*z >= a+w) == (z == 1)
                count += 1
    return count


def selection():
    count = 0
    # Integer numerator over (2*r)**n for independent inclusion.
    for n in range(1, 9):
        for r in range(1, n+2):
            q = 2*r
            for veto in range(n+1):
                for hit in range(n-veto+1):
                    none = n-veto-hit
                    prob = 0
                    for i in range(1, hit+1):
                        for j in range(none+1):
                            prob += comb(hit, i)*comb(none, j)*(q-1)**(n-i-j)
                    assert prob == (q-1)**veto * (q**hit - (q-1)**hit) * q**none
                    if hit and veto < r:
                        assert 2*q*prob >= q**n
                    assert q*prob <= hit * q**n
                    count += 1
    return count


def triangle():
    tuples = list(product(range(2), repeat=2))
    masks = [[p for i, p in enumerate(tuples) if m >> i & 1] for m in range(16)]
    count = 0
    for lists in product(masks, repeat=3):
        veto = any(len(s) > 1 for s in lists)
        local = all(lists) and all(
            any(z[1] == t[0] for z in lists[i] for t in lists[(i+1)%3])
            for i in range(3))
        expected = any(
            all(lists[i] == [(x[i-1], x[i])] for i in range(3))
            for x in product(range(2), repeat=3))
        assert ((veto or local) and not veto) == expected
        count += 1
    return count


if __name__ == "__main__":
    print("strips", strips(), "selection", selection(), "triangles", triangle())
