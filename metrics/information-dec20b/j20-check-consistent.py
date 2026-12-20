"""Check deterministic grouping, rounding and the sharp grid chain control."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def chains(n):
    # Exhaust all heavy-cell masks. Strict increase along a diagonal
    # supplies a cap witness even for perfect negative sorting.
    diagonals = {}
    for i, j in product(range(n), repeat=2):
        key = i-j
        diagonals[key] = diagonals.get(key, 0) | (1 << (i*n+j))
    peak = max(x.bit_count() for x in range(1 << (n*n))
               if all((x & diag).bit_count() <= 1 for diag in diagonals.values()))
    assert peak == 2*n-1
    return peak


def rounded(x, h):
    # Odd nearest integer, halfway away from zero.
    return (1 if x >= 0 else -1)*((2*abs(x)+h)//(2*h))


def test(r, h, w, budget, order):
    m = len(order)//2
    assert sorted(order) == list(range(2*m))
    raw = tuple(range(-r, r+1, 2))
    counts = [Counter() for _ in range(2*m+1)]
    states = [set() for _ in counts]
    # Count all possible suffixes under each *realized* raw prefix,
    # before identifying histories by any compressed state.
    target = filt = common = flips = tie = 0
    for x in product(raw, repeat=2*m):
        z = [rounded(a, h) for a in x]
        t = [x[i]*x[i+m] for i in range(m)]
        e = [z[i]*z[i+m]*h*h-t[i] for i in range(m)]
        truth = abs(sum(t)) <= w
        grid = abs(sum(t)+sum(e)) <= w
        mass = prod(comb(r, (a+r)//2) for a in x)
        if truth != grid:
            assert abs(abs(sum(t))-w) <= 2*max(abs(sum(e[:m//2])), abs(sum(e[m//2:])))
            flips += 1
        tie += abs(sum(t)) == w
        history = []
        open_slots = {}
        used = score = 0
        prefixes = []
        for i in (*order, None):
            state = (tuple(sorted(open_slots.items())), used, score)
            prefixes.append((tuple(history), state))
            if i is None:
                break
            history.append(x[i])
            used += z[i]**2
            j = i % m
            if j in open_slots:
                score += z[i]*open_slots.pop(j)
            else:
                open_slots[j] = z[i]
            assert 2*abs(score) <= used
        assert h*h*score == sum(t)+sum(e)
        accept = grid and used <= budget
        target += truth*mass
        filt += accept*mass
        common += (truth and accept)*mass
        suffix_count = 1
        for step in range(2*m, -1, -1):
            prefix, state = prefixes[step]
            if state[1] <= budget:
                states[step].add((prefix, state))
                counts[step][prefix] += suffix_count*accept
            if step:
                suffix_count *= comb(r, (prefix[-1]+r)//2)
    assert common > 0 and counts[0][()] == filt
    merged = dead = 0
    for step, layer in enumerate(states):
        seen = {}
        for prefix, state in layer:
            val = counts[step][prefix]
            if state in seen:
                assert seen[state] == val
                merged += 1
            seen[state] = val
        if step < 2*m:
            dead += sum(v == 0 for v in seen.values())
    return (1-Fraction(common, max(target, filt)), flips, tie), merged, dead


if __name__ == "__main__":
    print("diagonal maxima", [chains(n) for n in range(1, 5)])
    orders = [(0, 1, 2, 3, 4, 5), (0, 3, 1, 4, 2, 5), (3, 1, 0, 2, 5, 4)]
    for args in [(2, 1, 4, 24), (3, 2, 3, 9), (4, 3, 4, 5)]:
        rows = [test(*args, order) for order in orders]
        assert len({row[0] for row in rows}) == 1
        print(args, rows[0][0], "merged, null", [row[1:] for row in rows])
