"""Exact stress tests for the four-label chain review. No external packages."""
from fractions import Fraction as F
from itertools import combinations, product


def gate():
    # Fix the original ordered positions to (0, 1) and relabel symbols
    # independently to make the original word zero. A fresh view erases
    # one uniform position, whose replacement is conditionally uniform.
    m = q = 48
    yes = no = illegal = 0
    for position, letter in product(range(m), range(q)):
        word = [0] * m
        word[position] = letter
        if word[0] != 0:  # the original reader input is fixed
            illegal += 1
        elif any(word[2:]):  # the proposal differs from the visible part
            no += 1
        else:
            yes += 1
    assert (yes, no, illegal) == (95, 2162, 47)
    exceptional = F(yes + illegal, m * q)
    excess = F(2, 3) - F(4, 3) * (F(1, 3) * (1 - exceptional) + exceptional) - F(1, 6)
    assert excess == F(1, 1296)
    print("gate: accept, reject, illegal, excess", yes, no, illegal, excess)


def constants():
    # Account for selecting after seeing the flag, including inaccurate trials.
    cutoff = F(13, 40)
    assert F(1, 3) - F(4, 1000) - F(2, 1000) > cutoff
    assert cutoff - F(1, 1000) > F(8, 25)
    assert 2 * cutoff > 2 * F(3, 10)
    margin = F(8, 25) - F(2, 1000)
    selected = (1 + margin) / 2 - F(4, 3) * (1 - margin) / 2
    assert selected == F(613, 3000)
    d = 1 - F(3, 40) / F(3, 10)**2
    err = (F(1, 10**5) + 4 * F(1, 10**12) / F(1, 1000)**2) / d
    limit = err + (F(1, 6) + F(4, 3) * err) / selected
    play = d * (1 - limit)
    assert d == F(1, 6) and err == F(84, 10**6)
    assert limit < F(5, 6) and play > F(1, 36)
    distance = 1 / (F(2 * 10**10 + 1) * F(5, 1000)**2)
    bad = F(2, 10**5) + F(4, 10**6) + distance
    assert bad < F(1, 10**4) and play / 2 - bad > F(1, 100)
    print("selection upper bound, proceed lower bound", limit, play)


def bits(mask):
    while mask:
        i = (mask & -mask).bit_length() - 1
        yield i
        mask ^= 1 << i


def pruning():
    # The four nested edge sets use h at .16, g at .18, h at .20,
    # and g at .24. Exhaust the five possible membership patterns.
    n = 4
    all_tiles = (1 << n) - 1
    pairs = list(combinations(range(n), 2))
    runs = narrower_fails = 0
    for ranks in product(range(5), repeat=len(pairs)):
        levels = [[0] * n for _ in range(4)]
        for (i, j), rank in zip(pairs, ranks):
            for level in levels[:rank]:
                level[i] |= 1 << j
                level[j] |= 1 << i
        charge, drop, remove, mark = levels
        # Bad true tiles are already exceptions. Only nonbad true
        # tiles affect anchor choices. Other vertices remain unrestricted.
        for true in range(1, all_tiles + 1):
            for cap in (0, 1):
                # supplier and observer residuals, charged tiles, anchor count
                stack = [(all_tiles, all_tiles, 0, 0)]
                while stack:
                    s, o, exc, k = stack.pop()
                    assert not o & ~s
                    assert k * (cap + 1) <= n - s.bit_count()
                    choices = [i for i in bits(true)
                               if (remove[i] & s).bit_count() > cap]
                    if choices:
                        for i in choices:
                            stack.append((s & ~remove[i], o & ~drop[i],
                                          exc | (charge[i] & true), k + 1))
                        continue
                    keep = sum(1 << i for i in bits(o)
                               if (mark[i] & o).bit_count() <= cap)
                    assert not true & ~exc & ~keep
                    assert all((mark[i] & keep).bit_count() <= cap for i in bits(keep))
                    # Negative control: only pay for actual supplier removals.
                    narrower_fails += bool(true & s & ~keep)
                    runs += 1
    assert narrower_fails
    print("pruning: terminal choices, narrow charge failures", runs, narrower_fails)


def overlap():
    # Up to relabeling signs, all true tiles say plus. Each of four
    # initially kept tiles has a nonempty right side on three active
    # questions. False tiles can say either sign. A comparison touching
    # a true tile is plus. Even coincident fake comparisons may be arbitrary.
    n = 4
    full = (1 << n) - 1
    cases = wrong_before = 0
    for masks in product(range(1, 8), repeat=n):
        cover = [0] * (1 << n)
        for subset in range(1, 1 << n):
            lsb = subset & -subset
            cover[subset] = cover[subset ^ lsb] | masks[lsb.bit_length() - 1]
        edges = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)
                 if masks[i] & masks[j]]
        # 0 = true plus, 1 = fake plus, 2 = fake minus.
        for state in product(range(3), repeat=n):
            true = sum(1 << i for i, t in enumerate(state) if t == 0)
            if not true:
                continue
            minus = sum(1 << i for i, t in enumerate(state) if t == 2)
            wrong_before += bool(cover[true] & cover[minus])
            survivors = [full]
            for edge in edges:
                possible = (0,) if edge & true else (0, full)
                survivors = [live & ~(edge & (minus ^ sign))
                             for live in survivors for sign in possible]
            for live in survivors:
                assert live & true == true
                assert not cover[true] & cover[live & minus]
                # Default plus with a list of minus tiles, or vice versa.
                assert cover[live & ~minus] & cover[true] == cover[true]
                cases += 1
    assert wrong_before
    print("overlap: comparison assignments, unsafe inputs before filtering",
          cases, wrong_before)


if __name__ == "__main__":
    gate()
    constants()
    pruning()
    overlap()
