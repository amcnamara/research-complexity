"""Small Boolean controls for the block tests. No input files."""
from itertools import product, combinations
from collections import Counter


def dot(x, y):
    return (x & y).bit_count() % 2


def saturated(r, b, s, i, j, S):
    # First r words are rows of X, next s words columns of Y.
    mask = (1 << b)-1
    A = [mask, S]
    B = [mask, mask ^ S]
    L = [x | (1 << (b+p)) for p, x in enumerate(A)]
    R = [y | sum((int(p*q == 0) ^ dot(x, y)) << (b+p)
                 for p, x in enumerate(A)) for q, y in enumerate(B)]
    return [L[int(a == i)] for a in range(r)], [R[int(a == j)] for a in range(s)]


def saturations():
    pairs = omitted = 0
    r, s = 3, 4
    for b in range(1, 9):
        mask = (1 << b)-1
        for i, j, S in product(range(r), range(s), range(1 << b)):
            x, y = saturated(r, b, s, i, j, S)
            for a, c in product(range(r), range(s)):
                want = (a, c) != (i, j)
                assert bool(x[a] & y[c]) == want
                assert dot(x[a], y[c]) == want
                omitted += dot(x[a] & mask, y[c] & mask) != want
                pairs += 1
    assert omitted
    print("saturated outputs", pairs, "parity failures without padding", omitted)


def squeeze():
    # No evaluation on an interpolated table assumes that the table is legal.
    total = 0
    b = 3
    for x0, x1, y0, y1 in product(range(1 << b), repeat=4):
        left, right = (x0, x1), (y0, y1)
        for i, j in product(range(2), repeat=2):
            match = left[i] & right[j]
            if match:
                bit = match & -match
                assert dot(bit, bit)
                assert left[i] & bit and right[j] & bit
            else:
                hi, hj = saturated(2, b, 2, i, j, left[i])
                assert not dot(hi[i], hj[j])
                assert all(a & ~b == 0 for a, b in zip(left+right, hi+hj))
            total += 1
    print("Boolean inputs and outputs", total)


def views():
    # One factor at a time. Check simultaneous observations within the colors.
    b, r, s = 3, 3, 3
    counts = Counter()
    for h, j, S in product(range(r), range(s), range(1 << b)):
        x, y = saturated(r, b, s, h, j, S)
        for words, special in ((x, h), (y, j)):
            cells = [(a, t) for a in range(len(words)) for t in range(b+2)]
            for group in combinations(cells, 3):
                colors = [(a % 2, t % 2) for a, t in group]
                if len(set(colors)) != len(group):
                    continue
                # A channel also knows if the outer position is special.
                keys = [(a == special, a % 2, t % 2) for a, t in group]
                assert len(set(keys)) == len(keys)
                possible = [words[a] >> t & 1 for a, t in group]
                outcomes = {tuple(z and (key == choice) for key, z in zip(keys, possible))
                            for choice in keys+[None]}
                assert (0, 0, 0) in outcomes
                for e in range(3):
                    if possible[e]:
                        assert tuple(int(k == e) for k in range(3)) in outcomes
                counts[sum(possible)] += 1
    # Reusing a color in one observation need not expose singleton pulses.
    x, _ = saturated(r, b, s, 2, 1, 3)
    repeated = [(0, 0), (0, 2)]
    tied = {tuple((x[a] >> t & 1) and ((a % 2, t % 2) == channel)
                  for a, t in repeated) for channel in product(range(2), repeat=2)}
    assert tied == {(0, 0), (1, 1)} and (0, 1) not in tied
    print("grouped triples by supported cells", sorted(counts.items()))


def relay():
    # Four independent toggles on the two rank-one factors of each matrix.
    # At the output, zero tag picks the on value. The older untagged ports
    # use all switches, not a complement of a membership test.
    count = wrong = 0
    for b in range(1, 7):
        for i, j, S in product(range(2), range(2), range(1 << b)):
            x, y = saturated(2, b, 2, i, j, S)
            for a, c in product(range(2), repeat=2):
                nominal = dot(x[a], y[c])
                answers = {}
                for eta in range(16):
                    # y contains two generator columns with disjoint input classes.
                    routed = y[c]
                    for k in range(2):
                        if eta >> (2+k) & 1:
                            routed ^= y[k]
                    answers[eta] = dot(x[a], routed) ^ (eta >> a & 1)
                assert answers[0] == nominal
                assert set(answers.values()) == {0, 1}
                wrong += (not nominal) and any(answers.values())
                count += 1
    print("zero-tag cells", count, "false positives erasing output label", wrong)


if __name__ == "__main__":
    saturations()
    squeeze()
    views()
    relay()
