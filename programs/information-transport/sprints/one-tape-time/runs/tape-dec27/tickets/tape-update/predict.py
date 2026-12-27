"""Finite tests for the list relaxation in ceiling.md."""

from collections import Counter, defaultdict
from itertools import product


def ceil_log(x):
    return (x - 1).bit_length()


def predictor(words, start, length, capacity, full):
    """Use the least allowed list size. Return actual encoding and lists."""
    counts = defaultdict(Counter)
    for w in words:
        counts[w[:start]][w[start:start + length]] += 1
    limit = max(sum(c.values()) if full else len(c) for c in counts.values())
    names, lists = {}, {}
    for i, (p, children) in enumerate(counts.items()):
        if capacity >= ceil_log(len(words)):
            code, predicted = i, set(children)
        elif limit >= 2 ** length:
            code = 0
            predicted = {f"{j:0{length}b}" for j in range(2 ** length)}
        elif capacity < length:
            code, predicted = 0, set()
        else:
            q = capacity // length
            top = sorted(children, key=lambda b: (-children[b], b))[:q]
            predicted = set(top)
            code = int("".join(top + [top[0]] * (q - len(top))), 2)
            for b in set(children).difference(predicted):
                assert (q + 1) * children[b] <= sum(children.values())
                if full:
                    assert sum(children.values()) < 2 ** length
        assert 0 <= code < 2 ** capacity
        assert len(predicted) <= limit
        names[p] = code
        assert lists.setdefault(code, predicted) == predicted
    return names, lists


def verify(words, rounds, full=True):
    n = len(words[0])
    k = ceil_log(len(words))
    score = Counter()
    heavy = Counter()
    above = [Counter() for _ in range(max(1, k.bit_length()))]
    end = 0
    for start, length, capacity in rounds:
        assert end <= start < start + length <= n
        end = start + length
        name, lists = predictor(words, start, length, capacity, full)
        for word in words:
            if word[start:end] not in lists[name[word[:start]]]:
                score[word] += capacity
                if capacity >= length:
                    heavy[word] += 1
                for exp, rare in enumerate(above, 1):
                    if capacity > length * (1 << exp):
                        rare[word] += 1
                    count = rare[word]
                    assert count * exp <= k
                    if full:
                        assert count * (count + 1) * exp <= 2 * n
            m = heavy[word]
            assert m <= k
            if full:
                assert m * (m + 1) <= 2 * n
            assert score[word] <= n + k * k
    return max(heavy.values(), default=0)


def small_supports():
    words = [f"{j:03b}" for j in range(8)]
    schedules = [
        [(0, 3, c)] for c in range(5)
    ] + [
        [(0, 1, c), (1, 2, cc)] for c, cc in product(range(5), repeat=2)
    ] + [
        [(0, 1, c), (2, 1, cc)] for c, cc in product(range(5), repeat=2)
    ]
    tested = 0
    for mask in range(1, 256):
        selected = [w for i, w in enumerate(words) if (mask >> i) & 1]
        for schedule in schedules:
            for full in (True, False):
                verify(selected, schedule, full)
            tested += 1
    return tested


if __name__ == "__main__":
    print("support and schedule pairs", small_supports())
    # Enough distinct prefixes that two predictions fit but names for all
    # the prefixes need not. The third choice can miss at all three cuts.
    words = [
        f"{i:09b}" + "".join(f"{v:06b}" for v in row)
        for i in range(512) for row in product(range(3), repeat=3)
    ]
    assert verify(words, [(9 + 6 * i, 6, 12) for i in range(3)]) == 3
    print("three simultaneous charged misses attained for the top-two rule")
    # A two-bit block admits three distinct choices but 27 full tails.
    # With four name bits the top-two rule can miss at every cut in
    # the immediate-only model. The first full-cap list is universal.
    short = ["".join(f"{x:02b}" for x in row) for row in product(range(3), repeat=3)]
    cuts = [(2*i, 2, 4) for i in range(3)]
    assert verify(short, cuts, full=False) == 3
    assert verify(short, cuts, full=True) == 1
    print("immediate and full caps distinguished")
    # A smaller list limit breaks even the coarse upper bound. There is
    # one empty past and two possible next bits, so any singleton misses.
    for singleton in ({"0"}, {"1"}):
        assert max(3 * int(w not in singleton) for w in ("0", "1")) > 1 + 1 ** 2
    print("sub-capacity counterexample passed")
