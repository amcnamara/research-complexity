"""Exact checks of the fixed mixture geometry. No fitted factors or numerical rank."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def g(j):
    return (j-1)*(j-2)//2


def sums(rows):
    return Counter(pair for row in rows for pair in combinations(sorted(row), 2))


def collisions():
    # Opposite parities give disjoint lists with the same moments.
    # Add common fillers and repeat, reorder and combine the two lists.
    for r in (3, 4, 9, 14, 37):
        parity = [[], []]
        for x in product(range(2), repeat=3):
            a = {2*i+x[i] for i in range(3)} | set(range(6, r+3))
            assert len(a) == r and max(a) < 3*r
            parity[sum(x) % 2].append(frozenset(a))
        left, right = parity
        assert set(left).isdisjoint(right) and sums(left) == sums(right)
        assert sums(3*left) == sums(right[::-1]+2*left)
    # r=3, nine visible labels. All unused bits have zero price.
    left, right = [[frozenset(i for i in a if i < 6) for a in rows] for rows in parity]
    all_masks = list(map(frozenset, combinations(range(9), 3)))
    edge = {0, 2}
    # A physical tagged simplex with vertex scores 0, 0, -w_02, -1.
    # These are exactly the negatives of the deficits. Use pure rows
    # for the common dictionary, and the given mixture as its coefficients.
    def T(a):
        return 0, 0, int(edge <= a), 1

    def E(rows):
        return {i for i in range(4) if all(T(a)[i] == 0 for a in rows)}

    assert E(left) == E(right) == E(all_masks) == {0, 1}
    assert E(all_masks) < E([a for a in all_masks if not edge <= a])
    active = [set() for _ in range(4)]
    words = 0
    for s, t, *bits in product(range(2), repeat=11):
        def loss(a):
            j = sum(bits[i] for i in a)
            return t*(1-s)+(s-t)*j+j*(j-1)//2
        assert sum(map(loss, left)) == sum(map(loss, right))
        for a in all_masks:
            y = loss(a)
            assert y >= 0
            if y:
                for i, z in enumerate(T(a)):
                    if not z:
                        active[i].add(a)
        words += 1
    assert list(map(len, active)) == [84, 84, 77, 0]
    print("equal-moment pairs, words, active counts", 5, words, list(map(len, active)))


# Three labeled blocks of eight items. Four selectors, two reversed.
# Test all independent directions for the eight moves out of the middle
# block. Swap into the corresponding position of the destination block.
r = 14
items = range(24)
gaps = (24, 25)
selectors = (26, 27, 28, 29)
fillers = tuple(range(30, 42))
middle = tuple(range(8, 16))
dummy, x, y, z, opposite, xy, xz, yz = middle
products = ((x, y, xy), (x, z, xz), (y, z, yz))
labels = frozenset(range(3*r))
block = {j: j//8 for j in items}


def make(i, shift):
    maps = [{j: (j//8+u) % 3 for j in items} for u in range(4)]
    maps[i] = block.copy()
    if shift is not None:
        for j, right in zip(middle, shift, strict=True):
            k = j+8 if right else j-8
            maps[i][j], maps[i][k] = maps[i][k], maps[i][j]
        for u in range(4):
            if u != i:
                maps[u] = {j: ((j+u+2) % 24)//8 for j in items}
    assert all(Counter(p.values()) == {0: 8, 1: 8, 2: 8} for p in maps)
    masks = {}
    for j, l in product(items, range(2)):
        a = {j, gaps[l]} | {pin for u, pin in enumerate(selectors)
                            if (maps[u][j] > l) != (u >= 2)}
        a.update(fillers[:r-len(a)])
        assert len(a) == r
        masks[j, l] = frozenset(a)
    return masks


def add(out, coeff, rep):
    for a, k in rep.items():
        out[a] += coeff*k


def diff(out, coeff, fixed, u, v):
    out[fixed | {u}] += coeff
    out[fixed | {v}] -= coeff


@lru_cache(maxsize=20000)
def pairs(a):
    return tuple(combinations(sorted(a), 2))


def verify(target, rep, permitted):
    # Check every pair coordinate separately. Fixed row size then gives
    # the same identity for singles and mass.
    acc = Counter()
    assert sum(rep.values()) == 1
    for a, k in rep.items():
        if k:
            assert len(a) == r and a <= labels and permitted(a)
            for e in pairs(a):
                acc[e] += k
    assert acc == Counter(pairs(target))


def case(i, shift):
    pin = selectors[i]
    base = make(i, None)
    rival = make(i, shift)
    changed = {j: rival[j, shift[j-8]] for j in middle}
    ones = {pin, gaps[int(i < 2)]} | {j for j in items if j not in middle
                                      and ((block[j] < 1) != (i >= 2))}
    assert all(len(a & ones) in (0, 2) for a in changed.values())
    if len(changed[dummy] & ones) == 2:
        ones.add(dummy)
    zero = labels - ones - set(middle[1:])
    assert len(zero) >= r+2
    words = {}
    for a, b, c in product((0, 1), repeat=3):
        bits = (a, b, c, 1-a, (1-a)*(1-b), (1-a)*(1-c), (1-b)*(1-c))
        words[a, b, c] = ones | {u for u, bit in zip(middle[1:], bits) if bit}

    @lru_cache(None)
    def tight(A):
        return all(len(w & A) in (1, 2) for w in words.values())

    assert all(tight(A) for A in base.values())
    assert len(changed[dummy] & ones) in (0, 3)
    allowed = set(changed.values())

    def pad(exclude, n):
        a = frozenset(sorted(zero - exclude)[:n])
        assert len(a) == n
        return a

    def normal(s):
        return s | pad(set(), r-len(s))

    def move(A, B):
        # Express V(A)-V(B) in tight mask vectors, for equal active roles.
        assert A-zero == B-zero
        out = Counter()
        for plus, minus in zip(sorted(A-B), sorted(B-A), strict=True):
            R = B-{minus}
            avoid = {plus, minus}
            R0 = (pad(avoid, r-2) | {pin} if pin in R else
                  pad(avoid, r-3) | {x, opposite})
            diff(out, 1, R0, plus, minus)
            for u, v in zip(sorted(R-R0), sorted(R0-R), strict=True):
                C = pad(avoid | {u, v}, r-3) | {pin}
                diff(out, 1, C | {u}, plus, minus)
                diff(out, -1, C | {v}, plus, minus)
            B = R | {plus}
        assert B == A
        return out

    cert = {}
    for A in allowed:
        s = A-zero
        cert[s] = move(normal(s), A)
        cert[s][A] += 1

    def known(s):
        if s in cert:
            return cert[s]
        a = normal(s)
        assert tight(a)
        return Counter({a: 1})

    def derive(target, triple):
        # Replace three distinct padding labels independently. Even and
        # odd sides have equal pair incidences, including the common part.
        goal = frozenset(target)
        assert goal <= set(triple)
        out = Counter()
        fillers3 = tuple(sorted(zero))[:3]
        for mask in product((0, 1), repeat=3):
            s = frozenset(u for u, b in zip(triple, mask) if b)
            A = pad(set(), r) - {u for u, b in zip(fillers3, mask) if b}
            A = A | s
            if goal == s:
                add(out, 1, move(normal(s), A))
            else:
                sign = -1 if (len(s)+len(goal)) % 2 == 0 else 1
                add(out, sign, move(A, normal(s)))
                add(out, sign, known(s))
        cert[goal] = out

    tri = changed[dummy]-zero
    if tri:
        derive([], tuple(tri))
    for u in middle[1:]:
        tri = changed[u]-zero
        if len(tri) == 3:
            derive([u], tuple(tri))
    missing = 0
    for u, v, b in products:
        derive([u, b], (pin, u, b))
        derive([v, b], (pin, v, b))
        derive([u, v], (u, v, b))

        # Remove this product comparison. A physical quadratic reading
        # now vanishes on all tight and remaining rival masks while
        # detecting the padded pair. Other independent bits are zero.
        def contrast(A):
            ans = 0
            for a, c in product((0, 1), repeat=2):
                val = {x: 0, y: 0, z: 0, u: a, v: c}
                W = words[val[x], val[y], val[z]]
                ans += (1-2*(a != c))*g(len(W & A))
            return ans

        assert all(contrast(A) == 0 for A in base.values())
        assert {A for A in rival.values() if contrast(A)} == {changed[b]}
        assert contrast(normal(frozenset((u, v)))) == 1
        missing += 1
    derive([x, y, z], (x, y, z))
    cases = 0
    for bits in product((0, 1), repeat=3):
        S = frozenset(j for j, b in zip((x, y, z), bits) if b)
        verify(normal(S), known(S), lambda a: a in allowed or tight(a))
        for val, W in words.items():
            assert g(len(normal(S) & W)) == g(sum(a*b for a, b in zip(bits, val)))
        cases += 1
    return cases, missing


def check():
    counts = [0, 0, 0]
    for mode in (0, 2):
        for shift in product((0, 1), repeat=8):
            cases, missing = case(mode, shift)
            counts[0] += 1
            counts[1] += cases
            counts[2] += missing
    print("orientations and moves, vector certificates, deletion controls", *counts)


if __name__ == "__main__":
    collisions()
    check()
