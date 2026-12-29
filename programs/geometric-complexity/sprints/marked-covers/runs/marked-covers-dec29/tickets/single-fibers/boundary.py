"""Small controls for the common-meridian boundary in obstruction.md."""

from collections import Counter
from itertools import permutations, product

from family import ordinary

from verify import fixed, published


def chain():
    # D, X, Y at the initial seed. Index 1 is D, index 2 is X.
    # Always operate on the last old label and the indicated earlier one.
    b, word = 3, [1, 2]*5
    letters = "XDDXXXXDX"
    for anchor in letters:
        j = 1 if anchor == "D" else 2
        move = list(range(-j, -(b-1), -1))
        block = [-b]*4 + [b-1]*6 + [b]*5 + [1-b]*6
        word = move + block + [-i for i in reversed(move)] + word
        b += 1
    return letters, word


def plat(word):
    return [u for a in word for u in (1-2*abs(a), 2*a, 2*abs(a)-1)]


def valuation(t):
    assert t > 0
    return (t & -t).bit_length() - 1


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    f = published("framed-period/replay.py")
    mul, inv, perm = f["mul"], f["inv"], f["perm"]
    one, pairs, walk = f["ONE"], f["pairs"], f["trace"]
    d, x, y = perm((1, 2), (3, 4)), perm((1, 3), (2, 5)), perm((1, 2), (4, 5))
    z = perm((1, 5), (2, 4))
    h = mul(y, z)
    doubles = [p for p in permutations(one) if fixed(p) == 1 and mul(p, p) == one]

    # Three types of stabilizer. The second label of a two-braid is arbitrary.
    for exponent, expected in [(3, Counter({8: 1, 2: 4})), (5, Counter({8: 1, 1: 8}))]:
        stabilizers = Counter()
        for a in doubles:
            route = walk(pairs(d, a), plat([1]*exponent))
            if route is None:
                continue
            assert route[3] == one
            stabilizers[sum(mul(p, d) == mul(d, p) and mul(p, a) == mul(a, p)
                            for p in permutations(one))] += 1
        assert stabilizers == expected
        print(f"T(2,{exponent}) stabilizer histogram={dict(sorted(stabilizers.items()))}")

    # Overlap the last and first lanes, then use actual based words.
    # Check both choices of the active copy, including a zero payload.
    for payload in range(4):
        b = payload + 3
        old = ordinary(payload)
        both = old + [a + (b-1 if a > 0 else 1-b) for a in old]
        for active, bits in product(range(2), product(range(2), repeat=payload)):
            chosen = (d, x, y) + tuple(z if bit else y for bit in bits)
            if active:
                top = (d,)*(b-1) + chosen
            else:
                top = chosen + (chosen[-1],)*(b-1)
            assert walk(pairs(*top), plat(both))[3] == d
            selector = [b, b+1, b+2]*5 + [-b]*15
            marks = [selector]
            for i in range(payload):
                reading = []
                for j in [0, b-1]:
                    q = [j+2, j+3, j+2]
                    reading += q + [j+4+i, -j-3] + [-v for v in reversed(q)]
                marks.append(reading)
            assert [f["read"](top, w) for w in marks] == [
                d if bit else one for bit in (active,) + bits]
    print("two equal copies: 30 selector and payload vectors passed")

    def step(triple, letter):
        i = abs(letter) - 1
        a, b = triple[i:i+2]
        if letter > 0:
            triple[i:i+2] = b, mul(mul(b, a), b)
        else:
            triple[i:i+2] = mul(mul(a, b), a), a

    choices = {}
    for a, b in product(doubles, repeat=2):
        found = []
        for c in doubles:
            labels = [a, b, c]
            for s in [-2]*4 + [1]*6 + [2]*5 + [-1]*6:
                step(labels, s)
            if labels[2] == c:
                assert labels[:2] == [a, b]
                found.append(c)
        choices[a, b] = found
    assert Counter(map(len, choices.values())) == {1: 105, 2: 120}

    letters, word = chain()
    tails = [(d, x, y)]
    expected = (1, 0, 0)
    for anchor in letters:
        a = d if anchor == "D" else x
        tails = [old + (c,) for old in tails for c in choices[a, old[-1]]]
        r, s, t = expected
        expected = (r, s+t, s+t) if a == d else (r+s, r+s, t)
        counts = Counter(top[-1] for top in tails)
        assert tuple(counts[p] for p in (y, z, h)) == expected
    assert expected == (50, 50, 26) and len(set(tails)) == 126
    for top in tails + [(d,)*(3+len(letters))]:
        tour = walk(pairs(*top), plat(word))
        assert tour and tour[4] == 10 + len(letters)
        assert tour[3] == (one if top[1] == d else d)
    print(f"chain={letters} distribution={expected} ordinary={len(word)} "
          f"mixed_count={2+65*len(tails)}")

    def comm(a, b):
        return mul(mul(a, b), inv(mul(b, a)))

    assert comm(perm((2, 3, 4)), perm((1, 5, 2))) == perm((1, 2, 3))
    assert comm(perm((2, 3, 4)), perm((1, 3, 2))) == d

    for u, b, r in product(range(1, 34, 4), range(1, 17), range(1, 41)):
        count = ((u+8*b)**r - (u-8*b)**r) // 16
        assert valuation(count) == valuation(r*b)
        assert (count == r*b) == (r == 1 or (r == 2 and u == 1))
    print("two commutators and 5760 numerical valuation checks passed")


if __name__ == "__main__":
    run()
