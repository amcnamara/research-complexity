"""Independent finite checks. Run with Python 3.10+ and assertions enabled."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def outcome(K, labels, tests, right, z, base):
    """Use simultaneous deletions. The reader sees only base, switches and z."""
    live = set(K)
    for (i, j), answer in tests.items():
        for k in (i, j):
            if labels[k] != answer:
                live.discard(k)
    switches = [i for i in live if labels[i] != base]
    return base ^ any(z in right[i] for i in switches), live


def overlaps():
    """An arbitrary graph of pair questions, plus a private question at each tile."""
    K = range(4)
    pairs = list(combinations(K, 2))
    checked = cycles = 0
    for flags in product((0, 1), repeat=len(pairs)):
        graph = [p for p, flag in zip(pairs, flags) if flag]
        right = [{(i,)} | {e for e in graph if i in e} for i in K]
        cycle = all(len(S) == 3 for S in right)
        for t, labels in product(K, product((0, 1), repeat=4)):
            other = [e for e in graph if t not in e]
            for replies in product((0, 1), repeat=len(other)):
                # Only the edges touching t are forced.
                tests = {e: labels[t] for e in graph if t in e}
                tests.update(zip(other, replies))
                for z, base in product(right[t], (0, 1)):
                    result, live = outcome(K, labels, tests, right, z, base)
                    assert t in live and result == labels[t]
                    checked += 1
                    cycles += int(cycle)
    print("covering questions", checked, "including four-cycles", cycles)


def adversary():
    """Every single tape can fail the simultaneous overlap procedure."""
    K = range(5)
    pairs = list(combinations(K, 2))
    right = [{(i,)} | {e for e in pairs if i in e} for i in K]
    alpha = [(int(i == 0), i % 2) for i in K]

    def orientation(z):
        return sum(z) % 2

    def first(label, y, z, tape):
        if len(z) == 1:
            sign = alpha[z[0]][y]
        elif label[0] and 0 not in z:
            sign = 0  # this query is illegal for row zero
        else:
            sign = label[y] ^ (tape == z[1]-1)
        return sign ^ orientation(z)

    for x, y in product(K, (0, 1)):
        exact = alpha[x][y]
        for z in right[x]:
            truth = exact ^ orientation(z)
            assert sum(first(alpha[x], y, z, r) == truth for r in range(4)) >= 3

    # Duplicate each question with 37 distinct names and alternate orientations.
    # The one comparison on the original question still checks the same sign.
    cloned = [{(z, k) for z in S for k in range(37)} for S in right]
    for x, y in product(K, (0, 1)):
        labels = [a[y] for a in alpha]
        tests = {e: labels[x] if x in e else 0 for e in pairs}
        for (z, k), base in product(cloned[x], (0, 1)):
            sign, live = outcome(K, labels, tests, cloned, (z, k), base)
            flip = orientation(z) ^ (k % 2)
            assert x in live and (sign ^ flip) == (labels[x] ^ flip)
    print("renamed questions and defaults", sum(map(len, cloned))*4)

    # With x=y=0 every tape gets a different incident question wrong.
    # No choice from the single-tape menu meets the simultaneous test.
    labels = [a[0] for a in alpha]
    losses = 0
    for tape in range(4):
        tests = {e: first(alpha[0], 0, e, tape) ^ orientation(e) for e in pairs}
        # The prescribed default on a unanimous surviving list is its sole sign.
        for z in right[0]:
            answer, live = outcome(K, labels, tests, right, z, labels[tape+1])
            assert live == {tape+1} and answer != labels[0]
            losses += 1

    def fail(r):
        # The four strict-majority failure events are disjoint.
        return 4 * sum(F(comb(r, k)*3**(r-k), 4**r) for k in range(r//2+1, r+1))

    misses = sum(max(Counter(rs).values()) >= 4 for rs in product(range(4), repeat=7))
    assert F(misses, 4**7) == fail(7) == F(289, 1024) < F(1, 3)
    assert fail(101) < F(1, 10**5)
    print("bad one-tape decodes", losses, "seven-tape failure", fail(7),
          "101-tape failure below 1/100000")


def dyadic():
    """Duplicate edges, nonintegral optimum and public sampling at unit mass."""
    # P is inequality on four letters. Each ordered pair is covered by
    # two directed 2-versus-2 cuts, each of weight 1/2. Each rectangle
    # has at most four of the twelve legal pairs.
    letters = range(4)
    cuts = list(map(set, combinations(letters, 2)))
    assert all(sum(x in c and z not in c for c in cuts) == 2
               for x, z in product(letters, repeat=2) if x != z)
    assert all(k*(4-k) <= 4 for k in range(5))
    # For five letters all ten 2-versus-3 cuts of weight 1/3 give
    # optimum 10/3, certified by 20/6. Split one weight into tiny pieces.
    letters = range(5)
    cuts = list(map(set, combinations(letters, 2)))
    assert max(k*(5-k) for k in range(6)) == 6
    cases = 0
    for pieces in (1, 3, 29, 251):
        law = [(cuts[0], F(1, 10*pieces))]*pieces + [(c, F(1, 10)) for c in cuts[1:]]
        count = len(law)
        mesh = 1 << (2*count-1).bit_length()
        weights = [-(-mesh*p//2) for _, p in law]
        assert sum(weights) <= mesh
        weights[-1] += mesh-sum(weights)
        for x, z in product(letters, repeat=2):
            if x == z:
                continue
            assert sum(p for c, p in law if x in c and z not in c) == F(3, 10)
            prob = F(sum(a for (c, _), a in zip(law, weights) if x in c and z not in c), mesh)
            assert prob >= F(3, 20)
            assert (1-prob)**27 + F(1, 8) < F(1, 3)
            cases += 1
    # At w=1 every positive-weight rectangle contains every legal pair.
    for copies in (1, 2, 257):
        law = [F(1, copies)]*copies
        assert sum(law) == 1 and sum(law[:-1]) < 1
        assert sum(law)**8 == 1
    print("fractional sampling cases", cases, "plus three unit-mass splits")


def conditional(joint):
    return [[F(a, sum(row)) for a in row] for row in joint]


def multiply(A, B):
    return [[sum(p*q for p, q in zip(row, col)) for col in zip(*B)] for row in A]


def resampling():
    """Maximize the fresh-tape test separately at each observer atom."""
    def gain(law, labels):
        to_y = conditional(law)
        to_x = conditional(list(zip(*law)))
        count = max(labels)+1
        f = [[int(label == j) for j in range(count)] for label in labels]
        one = multiply(to_x, f)
        three = multiply(to_x, multiply(to_y, one))
        norm = sum(map(sum, law))
        return sum(F(sum(col), norm)*sum(max(F(0), a-F(4, 3)*b) for a, b in zip(row, avg))
                   for col, row, avg in zip(zip(*law), one, three))

    def noisy(n):
        return [[1+n*(i == j) for j in range(n)] for i in range(n)]

    laws = [noisy(4), [[0, 6, 1], [3, 2, 0], [0, 1, 2], [1, 4, 3]]]
    values = [gain(law, labels) for law in laws for labels in product(range(4), repeat=4)]
    assert max(values) == F(1, 6) == gain(noisy(4), range(4))
    assert gain(noisy(5), range(5)) == F(1, 5)
    print("resampling tests", len(values), "four labels", max(values), "five labels", F(1, 5))


def sketches():
    """Direct label sampling against every sign table on two tapes and four labels."""
    law = [[0, 6, 1], [3, 2, 0], [0, 1, 2], [1, 4, 3]]
    steps = [conditional(list(zip(*law))), conditional(law)]
    tapes = [(F(1, 4), [2, 3, 0, 1]), (F(3, 4), [3, 2, 3, 1])]
    directions = list(product((F(-1, 2), F(1, 2)), repeat=8))
    # For each state keep the endpoint law on original suppliers. Independently
    # update projected means on all 256 signs by alternating expectations.
    dist = [[F(i == j) for j in range(4)] for i in range(4)]
    scores = [[sum(p*e[4*r+labels[x]] for r, (p, labels) in enumerate(tapes))
               for e in directions] for x in range(4)]
    checked = 0
    for j in range(9):
        for i, probs in enumerate(dist):
            sent = [F(0)]*8
            for r, (p, labels) in enumerate(tapes):
                for x, q in enumerate(probs):
                    sent[4*r+labels[x]] += p*q
            assert sum(sent) == 1
            for k, e in enumerate(directions):
                observed = sum(p*z for p, z in zip(sent, e))
                assert observed == scores[i][k]
                checked += 1
        dist = multiply(steps[j % 2], dist)
        scores = multiply(steps[j % 2], scores)
    print("endpoint sketch checks", checked)


def reverse_table():
    """Exercise all possible branches as installed rows, including local flags."""
    checked = 0
    for length in range(7):
        for x in range(8):
            def forward(history):
                return (x + sum((i+1)*b for i, b in enumerate(history))) % 4

            def terminal(history):
                return (int(sum(history) == x), (x ^ sum(history)) % 4)

            rows = {r: (tuple(forward(r[:t]) for t in range(length)), terminal(r))
                    for r in product((0, 1), repeat=length)}
            assert len(rows)*(2*length+3) == 2**length*(2*length+3)
            for y in range(8):
                prefix = ()
                for t in range(length):
                    options = {row[0][t] for r, row in rows.items() if r[:t] == prefix}
                    assert options == {forward(prefix)}
                    a, = options
                    prefix += ((y ^ a ^ t) % 2,)
                assert rows[prefix][1] == terminal(prefix)
                checked += 1
    print("padded reverse tables", checked)


if __name__ == "__main__":
    overlaps()
    adversary()
    dyadic()
    resampling()
    sketches()
    reverse_table()
