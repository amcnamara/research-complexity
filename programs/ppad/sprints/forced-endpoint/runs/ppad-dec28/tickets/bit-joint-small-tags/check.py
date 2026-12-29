"""Finite checks for the one-and-three comparison. Run with python3 -B."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, gcd


def subsets(words):
    for size in range(len(words) + 1):
        for sub in combinations(sorted(words), size):
            yield frozenset(sub)


def legal(words, picks):
    return (picks <= words
            and (len(words) > 3 or len(picks) <= 1)
            and (len(words) != 3 or len(picks) == 1))


def choices(words):
    return [pick for pick in subsets(words) if legal(words, pick)]


def extend(words, picks, total):
    assert words <= total and legal(words, picks)
    if len(total) == 3 and not picks:
        picks = picks | {min(total - words)}
    assert legal(total, picks)
    return picks


def shared_slot(groups, total, slot):
    union = frozenset().union(*groups)
    assert len(union) == sum(map(len, groups)) <= 3
    draw = frozenset(sorted(union)[slot:slot + 1])
    singles = tuple(g & draw for g in groups)
    triple = extend(union, draw, total)
    assert all(legal(g, p) and p == g & triple for g, p in zip(groups, singles))
    return singles, triple


def slots():
    cases = 0
    for size in range(4):
        total = frozenset(range(size))
        # 3 means a new word belonging to none of the protected lists.
        for owners in product(range(4), repeat=size):
            groups = tuple(frozenset(k for k in total if owners[k] == i)
                           for i in range(3))
            laws = [Counter() for _ in groups]
            for slot in range(3):
                singles, _ = shared_slot(groups, total, slot)
                for law, pick in zip(laws, singles):
                    law[pick] += 1
            for group, law in zip(groups, laws):
                assert all(law[frozenset([k])] == 1 for k in group)
                assert law[frozenset()] == 3 - len(group)
            cases += 1
    return cases


def merges():
    # A requests any of its active words. B has only old active requests.
    # Enforce the entire pick of A and all old answers, including zeroes.
    extensions = merges = 0
    for size in range(6):
        total = frozenset(range(size))
        for a in subsets(total):
            for pa in choices(a):
                full = extend(a, pa, total)
                assert full & a == pa
                extensions += 1
                if size > 3:
                    continue
                for old in subsets(a):
                    for b in subsets(total):
                        if not old <= b:
                            continue
                        for pb in choices(b):
                            if pa & old != pb & old:
                                continue
                            for req in subsets(old):
                                assert full & req == pb & req
                                merges += 1
    # Two private positive requests on distinct words need not merge.
    assert all(not {0, 1} <= p for p in choices(frozenset(range(3))))
    # A previous first choice can disappear on an unconstrained large block.
    assert legal(frozenset(range(4)), frozenset({4}) & frozenset(range(4)))
    return extensions, merges


def nested(n):
    """Two actual selector blocks on raw rows of one and three marks."""
    laws = {}
    marginals = defaultdict(Counter)
    joint = Counter()
    escaped = samples = 0
    for marks in permutations(range(n), 3):
        conditional = [Counter() for _ in marks]
        first = tuple(frozenset([i]) for i in marks)
        for s, t in product(range(3), repeat=2):
            b1, t1 = shared_slot(first, frozenset(marks), s)
            # Two active words per marked winner, plus one word per
            # marked increasing triple. The latter is new in the extension.
            second = tuple(frozenset((i, j) for i in win for j in (0, 1))
                           for win in b1)
            total = (frozenset((i, j) for i in t1 for j in (0, 1))
                     | {tuple(sorted(marks))})
            b2, t2 = shared_slot(second, total, t)
            assert len(t1) == len(t2) == 1
            joint[tuple(map(bool, b1))] += 1
            escape = True
            for pos, (i, a, b) in enumerate(zip(marks, b1, b2)):
                view = (bool(a), next(iter(b))[1] if b else -1)
                conditional[pos][view] += 1
                exceptional = (i + 1 + int(view[0]) + view[1] + 1) % n
                for other, j in enumerate(marks):
                    if other != pos:
                        marginals[pos, i, view, other][j] += 1
                        escape &= j != exceptional
            escaped += int(escape)
            samples += 1
        for i, law in zip(marks, conditional):
            assert law == laws.setdefault(i, law)
            assert law == {(False, -1): 6, (True, -1): 1, (True, 0): 1,
                           (True, 1): 1}
    for (_, i, _, _), counts in marginals.items():
        assert set(counts) == set(range(n)) - {i}
        assert len(set(counts.values())) == 1
    assert all(sum(event) == 1 for event in joint)
    assert (samples - escaped) * (n - 1) <= samples * 6
    assert escaped > 0
    return escaped, samples


def signed(x, pads=0):
    return ([1, -1] * pads + [1 if x >= 0 else -1] * abs(x))


def repair(sign, a, b):
    tags = ([sign, -sign, 1] + [-x for x in a] * 2 + [-y for y in b]
            + [x*y for x in a for y in b] * 3)
    assert tags[0] == sign and set(tags) <= {1, -1}
    assert len(tags) == 3 + 2*len(a) + len(b) + 3*len(a)*len(b)
    assert sum(tags) == 1 - 2*sum(a) + sum(b)*(3*sum(a) - 1)
    return tags


def signs():
    cases = 0
    for sign in (-1, 1):
        for bit in (0, 1):
            diff = bit - sign
            direct = [sign] + signed(diff)
            assert sum(direct) == bit and len(direct) <= 3
            assert sum(repair(sign, signed(bit, 1), signed(bit, 2))) == 1
    for x, y, v in product(range(-5, 6), repeat=3):
        for ss in product((-1, 1), repeat=3):
            lists = [repair(sign, signed(score, k), signed(v, 2-k))
                     for k, (sign, score) in enumerate(zip(ss, (x, y, 1-x-y)))]
            assert sum(map(sum, lists)) == 1
            cases += 1
    assert sum(sum(repair(-1, signed(z), signed(z))) for z in (1, 0, 0)) == 3
    return cases


def two_presentations():
    # Check the bounded coefficient ranges and instantiate the signed codes.
    feasible = total = 0
    for c, d in product(range(-12, 13), repeat=2):
        left, right = 3*c - 1, 3*d - 1
        coeffs = [(u, (2-left*u)//right) for u in range(abs(right))
                  if (2-left*u) % right == 0]
        assert bool(coeffs) == (2 % gcd(left, right) == 0)
        total += 1
        if not coeffs:
            continue
        feasible += 1
        u, v = coeffs[0]
        assert abs(v) <= 2 + abs(left)
        a = 1 - u*c - v*d
        assert 3*a + u + v == 1
        for sign in (-1, 1):
            x, y = signed(c, 2), signed(d, 3)
            tags = ([sign, -sign] + signed(a)
                    + [s*t for s in signed(u) for t in x]
                    + [s*t for s in signed(v) for t in y])
            assert sum(tags) == 1
            assert len(tags) == 2 + abs(a) + abs(u)*len(x) + abs(v)*len(y)
    return feasible, total


def pad():
    # Exhaust all overlaps of blocked and marked indices on a tiny row.
    universe = frozenset(range(8))
    half = [a for a in subsets(universe) if len(a) <= 4]
    for marked, blocked in product(half, repeat=2):
        extra = frozenset(sorted(universe - marked - blocked)[:4-len(marked)])
        assert extra.isdisjoint(marked | blocked) and len(marked | extra) == 4
    return len(half)**2


def dense(n, count):
    # All raw indices are marked. Both input lists have n cancelling
    # pairs in addition to a single positive entry at every projected word.
    pairs = count + 2 * (count + 1) * comb(count, 4)
    for sign in (-1, 1):
        tags = repair(sign, signed(1, n), signed(1, n))
        assert len(tags) == 3 + 3*(2*n + 1) + 3*(2*n + 1)**2
        assert sum(tags) == 1
        two = [sign, -sign] + 2*signed(2, n) + [-s for s in signed(3, n)]
        assert sum(two) == 1 and len(two) == 6*n + 9
    # The first- and second-order correction below totals 1 for sizes
    # one and three but accepts 1 + k + C(k,2) terms above rank k.
    for r in (1, 3):
        assert sum(1 - k + comb(k, 2) for k in range(r)) == 1
    k = pairs - 1
    assert 1 + k + comb(k, 2) >= 2**n
    return pairs, len(tags), len(two), 1 + k + comb(k, 2)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    print("slot partitions", slots())
    print("extensions, merges", merges())
    print("nested escapes, samples", nested(13))
    print("two presentations feasible, tested", two_presentations())
    print("padding cases", pad())
    print("signed triple cases", signs())
    for n in (3, 8, 16):
        for count in (2**(n-1), 2**n):
            print("dense", n, count, "pairs, repair, two presentations, rank terms", dense(n, count))
