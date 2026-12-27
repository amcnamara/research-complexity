"""Exact adverse tests for the frozen grid. Run with python3 -B grid.py."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, isqrt

TAGS = frozenset(range(5))


def tiles(r, c, bias):
    """Tile (i, a, S) requires word[i] = a, j in S, reader tag outside S."""
    for i, a in product(range(r), range(c)):
        for size, fraction in ((2, bias), (3, 1-bias)):
            for subset in combinations(TAGS, size):
                yield (i, a, frozenset(subset)), fraction / 3


def rectangle_capacity(r, c):
    # All nonempty left sides, ignoring independent sign coordinates.
    # Maximize the right side by taking *every* common question.
    rows = tuple(product(product(range(c), repeat=r), TAGS))
    right = [sum(1 << (5*(i*c+a)+k)
                 for i, a in enumerate(word) for k in TAGS-{j})
             for word, j in rows]
    full = (1 << (5*r*c))-1
    best = visited = 0

    def visit(start, joint, size):
        nonlocal best, visited
        for i in range(start, len(rows)):
            meet = joint & right[i]
            if meet:
                visited += 1
                best = max(best, (size+1)*meet.bit_count())
                visit(i+1, meet, size+1)

    visit(0, full, 0)
    assert best == 6*c**(r-1)
    assert F(len(rows)*r*4, best) == F(10*r*c, 3)
    return visited


def check_weights(r, c, bias):
    covering = tuple(tiles(r, c, bias))
    w = F(10*r*c, 3)
    assert sum(weight for _, weight in covering) == w
    mass = defaultdict(F)
    for (i, a, subset), weight in covering:
        for j in subset:
            for k in TAGS-subset:
                mass[i, a, j, k] += weight
    assert len(mass) == r*c*20 and set(mass.values()) == {1}
    # Distinguish only by naming a sampled tile witnessing the required endpoint.
    # Failure on the same fixed question tag k=1 and supplier tag j=0 for
    # both possible hidden columns has this probability for one draw.
    miss = sum(weight for (i, a, s), weight in covering
               if not (i == 0 and a in (0, 1) and 0 in s and 1 not in s)) / w
    assert miss == 1-2/w
    n = ceil(8*w)
    assert (1-1/(2*w))**n < F(1, 50)
    return w, miss


def public_tapes():
    # Eight equiprobable choices. Send only the two surviving signs.
    return tuple(product((0, 0, 1, 2), (0, 1)))


def protocol(r, c):
    cases = maximum = 0
    width = (c-1).bit_length()
    left, right = (2+r*width, 1) if r <= c else (2, c)
    for word, signs in product(product(range(c), repeat=r), product(range(2), repeat=3)):
        messages = []
        for omit, guess in public_tapes():
            header = tuple(bit for j, bit in enumerate(signs) if j != omit)
            body = tuple(int(digit) for a in word for digit in format(a, f'0{width}b'))
            message = header + (body if r <= c else ())
            assert len(message) == left
            messages.append((omit, guess, message))
        for i, slot, table in product(range(r), range(3), product(range(2), repeat=c)):
            a = word[i]
            exact = table[a] ^ signs[slot]
            errors = 0
            for omit, guess, msg in messages:
                predictions = list(msg[:2])
                predictions.insert(omit, guess)
                bit = predictions[slot]
                if r <= c:
                    start = 2+i*width
                    pos = int(''.join(map(str, msg[start:start+width])), 2)
                    report = (bit ^ table[pos],)
                else:
                    report = tuple(bit ^ val for val in table)
                assert len(report) == right
                output = report[0] if r <= c else report[a]
                assert output == (bit ^ table[a])
                errors += output != exact
            # Any mask, tag and clone admitting this input gives the same answer.
            maximum = max(maximum, errors)
            cases += 1
    assert maximum == 2
    return cases, (left, right)


def biased_questions():
    # Full overlap on a rare legal clone and arbitrary partial overlap elsewhere.
    # Even sending signs without noise cannot rescue this *single-sign* rule.
    r, c = 16, 16
    w, miss_both = check_weights(r, c, F(1, 32))
    m = isqrt(ceil(w)-1)+1
    # With no sampled witness for either tagged cell, a common sign for the
    # observer cannot represent both answers. This imposes no such constraint
    # on a report read together with the actual column.
    assert miss_both**m / 2 > F(1, 3)
    # A stronger collision: no sample contains either left row exclusively.
    # Both rows use tag 0, differ at position zero only, same sign vector.
    separating = sum(weight for (i, a, s), weight in tiles(r, c, F(1, 32))
                     if i == 0 and a in (0, 1) and 0 in s)
    assert (1-separating/w)**m / 2 > F(1, 3)
    for clones in (3, 2**80+1):
        # Two masks, with different tables and a single common clone.
        masks = (lambda t: t in (0, clones-1), lambda t: 1 <= t < clones)
        tables = (tuple(a % 2 for a in range(c)), tuple(int(a == 0) for a in range(c)))
        for den in (8, 10**12):
            rare = F(1, den)
            for bit, y in product((0, 1), repeat=2):
                # Masses on the common clone and a private clone respectively.
                law = ((clones-1, rare), (y, 1-rare))
                assert all(masks[y](t) for t, _ in law)
                assert sum(p for t, p in law if masks[1-y](t)) == rare
                exact = bit ^ tables[y][0]
                for a in (0, 1):
                    # A decoder that only fails on the common clone might
                    # look excellent on this law. The pointwise test sees it.
                    target = bit ^ tables[y][a]
                    assert (target == exact) == (a == 0)
                    errs = [(t, p, (target ^ int(masks[1-y](t))) != target)
                            for t, p in law]
                    assert sum(p for _, p, err in errs if err) == rare
                    assert max(err for _, _, err in errs) == 1
    lower = (1-separating/w)**m / 2
    assert lower > F(43, 100)
    return m, w, separating, float(lower)


if __name__ == '__main__':
    for r, c in ((1, 2), (1, 3), (2, 2), (3, 2)):
        print("grid, nonempty rectangle closures", (r, c), rectangle_capacity(r, c))
    for r, c in ((1, 2), (1, 4), (2, 2), (2, 3), (3, 2), (4, 2)):
        print("grid, legal word/sign/row/slot/table cases, lengths",
              (r, c), *protocol(r, c))
    for r, c in ((1, 2), (3, 5), (2, 41), (41, 2)):
        for bias in (F(1, 32), F(1, 2), F(31, 32)):
            check_weights(r, c, bias)
    print("draws, weight, separating mass, error lower bound", *biased_questions())
