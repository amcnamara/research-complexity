"""Exact checks of conditional counting and tape identities. No path search."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial


# Local observations of pairs of names, one pair per marker. Each pair
# occupies one marker slot and its immediately following blank slot.
# The bit at a pair is the second component of the name in the marker
# slot. All unseen pairs are symmetric. Only six pairs may be opened.
N, LIMIT = 11, 6


@cache
def mass(bits, ones):
    assert 0 <= ones <= bits <= LIMIT
    ans = F(1)
    for i in range(ones):
        ans *= F(N, 2)-i
    for i in range(bits-ones):
        ans *= F(N, 2)-i
    for i in range(bits):
        ans /= N-i
    return ans


def local():
    partitions = 0
    for m in range(LIMIT+1):
        for ones in range(m+1):
            p = mass(m, ones)
            assert p > 0
            if m < LIMIT:
                assert mass(m+1, ones)+mass(m+1, ones+1) == p
                partitions += 1
    first = N*mass(1, 1)
    second = first+N*(N-1)*mass(2, 2)
    assert first == F(N, 2) and second == first**2
    # Zero variance about a noninteger mean excludes a joint distribution.
    assert first.denominator == 2
    print("one-bit marginal identities", partitions, "mean", first, "variance", second-first**2)


def marker_prefix():
    # Retain the first two markers at their actual names. The following
    # sums are over indices and actual named placements. A nearer slot
    # already in a known pair adds no new independent bit.
    tests = extra = coincidences = 0
    for bits in product((0, 1), repeat=2):
        known = dict(enumerate(bits))
        denom = mass(2, sum(bits))
        for l in range(3):
            tail = F(0)
            for i in range(N):
                markers = positions = F(0)
                for far in permutations(range(i+1, N), l):
                    need = {i, *far}-known.keys()
                    for values in product((0, 1), repeat=len(need)):
                        fixed = known | dict(zip(sorted(need), values))
                        t, ones = len(fixed), sum(fixed.values())
                        w = mass(t, ones)/denom
                        markers += w
                        # The pivot's own pair has no nearer slots.
                        for j in range(i):
                            for member in (0, 1):
                                if j in fixed:
                                    positions += w
                                    if member == fixed[j]:
                                        coincidences += 1
                                else:
                                    # Either bit puts this name before i.
                                    positions += (mass(t+1, ones)+mass(t+1, ones+1))/denom
                                    extra += 1
                markers /= factorial(l)
                positions /= factorial(l)
                assert markers == comb(N-1-i, l)
                assert positions == 2*i*markers
                if i >= 2:
                    tail += positions
                tests += 1
            assert tail <= (2*N)**2*comb(N-3, l)
    assert extra and coincidences
    print("pivot sums", tests, "new pair readings", extra,
          "nearer retained markers", coincidences)


def features(stack):
    markers = [(i, v) for i, v in enumerate(stack) if v]
    out = []
    for l in range(4):
        count = first = second = pos = 0
        for chosen in combinations(markers, l+1):
            j, letter = chosen[0]
            count += 1
            first += letter == 1
            second += letter == 2
            pos += j
        out.append((count, first, second, pos))
    return out


def motion():
    comparisons = misses = blank = initial = 0
    for n in range(8):
        for stack in product(range(3), repeat=n):
            N0 = sum(bool(x) for x in stack)
            shorter = features(stack)
            for x in range(3):
                longer = features((x,)+stack)
                for l, ((a, b, c, p), (u, v, w, q)) in enumerate(zip(shorter, longer)):
                    mult = comb(N0, l)
                    assert u-a == bool(x)*mult
                    assert v-b == (x == 1)*mult and w-c == (x == 2)*mult
                    assert q-p == a
                    assert q-a == p
                    assert q-u == p-bool(x)*mult
                    misses += q-u != p
                    blank += x == 0 and q != p
                    initial += x != 0 and N0 == 0 and l == 0
                    comparisons += 1
    assert misses and blank and initial
    print("push/pop comparisons", comparisons, "wrong subtractions", misses,
          "blank shifts", blank, "first marker", initial)


def timers():
    # Joint signal propagation only, independent of tape contents.
    cases = signals = 0
    for g in range(1, 8):
        for d in range(1, 6):
            heads = [0]*d
            steps = [1]*d
            for tick in range(1, (g+2)**d+1):
                outgoing = True
                for i in range(d):
                    if not outgoing:
                        break
                    if heads[i]+steps[i] in range(g+2):
                        heads[i] += steps[i]
                        outgoing = False
                    else:
                        steps[i] *= -1
                    assert outgoing == (tick % (g+2)**(i+1) == 0)
                    signals += 1
                assert outgoing == (tick == (g+2)**d)
            cases += 1
    print("timer cases", cases, "signals", signals)


if __name__ == '__main__':
    local()
    marker_prefix()
    motion()
    timers()
