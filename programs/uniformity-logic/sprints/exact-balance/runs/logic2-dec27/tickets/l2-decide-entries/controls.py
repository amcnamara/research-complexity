"""Finite checks for (1)-(20). Use python3 -B controls.py without -O."""
from itertools import combinations_with_replacement, product
from math import prod


def floor(r):
    value = 2 * (1 << r) // 3
    assert value == int(("10" * r)[:r], 2)
    return value


def access():
    # These two different sources have the same clean old bits. Test every
    # word through length 11, enough to evaluate all prefixes in the slots.
    def event(i, w, hot, cold):
        r = 8 + i
        return i != cold and (w >> (11 - r)) < floor(r) + (i == hot)

    def report(slot, hot, cold):
        name = sum(1 << b for b in range(3) if any(i >> b & 1 for i in slot))
        weight = sum(any(event(i, w, hot, cold) for i in slot)
                     for w in range(1 << 11))
        assert 3*weight >= 2*(1 << 11)
        return name, 1

    assert report([1, 2], 1, 3) == report([3], 3, 1) == (3, 1)
    for mask in range(256):
        values = [i for i in range(8) if mask >> i & 1]
        occupied = bool(values)
        pair = any(i != j for i in values for j in values)
        name = sum(1 << b for b in range(3) if any(i >> b & 1 for i in values))
        assert (occupied and not pair) == (len(values) == 1)
        if occupied and not pair:
            assert values == [name]
    for r in range(8, 16):
        cut = floor(r)
        assert 3 * cut < 2 * (1 << r) < 3 * (cut + 1)
        # A high and a floor with their alternating probe membership swapped.
        hot = set(range(cut + 1))
        warm = set(range(cut))
        hot.remove(cut)
        hot.add(cut + 1)
        warm.remove(0)
        warm.add(cut)
        assert len(hot) == cut + 1 and cut not in hot
        assert len(warm) == cut and cut in warm
    print("Forced phantom 3, all 256 slots, both probe edits passed")


def records():
    # Four seeds, eight records. A toy next-state rule depends on the seed.
    # The existential defect may have many possible locations.
    checked = 0
    for r in range(8, 12):
        for scores in product((-1, 0, 1), repeat=4):
            count = 0
            valid = [0]*4
            for w in range(1 << r):
                if w >= 64:
                    count += w < floor(r) + 4
                    continue
                u, rec, tag = w >> 4, (w >> 1) & 7, w & 1
                states = [0] + [(rec >> k) & 1 for k in range(3)]
                bad = any(states[k+1] != ((states[k]+u+k) & 1)
                          for k in range(3))
                valid[u] += not bad
                count += bad or tag < 1 + scores[u]
            assert valid == [2]*4
            assert count == floor(r) + sum(scores)
            assert (3*count >= 2*(1 << r)) == (sum(scores) > 0)
            checked += 1
    print(checked, "word-count and sign tests passed")


def rounds():
    # One bit per round, B = n = 1. Count valid seeds with integer weights.
    def masses(first, second, p1):
        return {(x, y): (first * 2**p1 if x else 1) *
                (second[x] * 2**4 if y else 1)
                for x, y in product(range(2), repeat=2)}

    for first, a, b in product(range(3), repeat=3):
        second = [a, b]
        x = int(first > 0)
        true = x, int(second[x] > 0)
        counts = masses(first, second, 10)
        assert 2*counts[true] > sum(counts.values())
    # Equal weights per layer can reverse the majority in (10).
    wrong = masses(1, [2, 0], 4)
    assert wrong[0, 1] == 32 and wrong[1, 0] == 16
    print("27 two-round trees passed, equal local weights can fail")


def score(turns, top, scale=1):
    exponent = 2 * (len(turns) + 1)

    def p(x):
        return prod(x + (scale << q) for q in range(top+1)) ** exponent

    main = [p(x) for x in turns]
    return prod(main) - sum(p(-x)*prod(main[:j])*prod(main[j+1:])
                            for j, x in enumerate(turns))


def winners(mass, variant, scale=1, bits=0):
    n = len(mass).bit_length() - 1
    result = []
    for i in range(1 << n):
        row, turns = mass, []
        for j in reversed(range(n)):
            h = 1 << j
            c, d = sum(row[:h]), sum(row[h:])
            if variant == "few":
                x, q = 2*h - 1 - 2*c, n
            elif variant == "mean":
                x, q = 2*d - 2*c + 1, bits+n+2
            else:
                x, q = 2*((2*h-1)*scale - 2*c), n+2
            left = (i >> j) & 1 == 0
            turns.append(x if left else -x)
            row = row[:h] if left else row[h:]
        if score(turns, q, scale) > 0:
            result.append(i)
    assert len(result) <= 1
    return result


def descent():
    checked = 0
    for size in range(8):
        for labels in combinations_with_replacement(range(8), size):
            mass = [labels.count(i) for i in range(8)]
            i, = winners(mass, "few")
            assert mass[i] == 0
            checked += 1
    for mass in product((0, 1, 2, 257, 2**15), repeat=4):
        winners(mass, "few")  # May be off promise.
        i, = winners(mass, "mean", bits=16)
        assert 4*mass[i] <= sum(mass)
        assert not winners(mass, "scaled", 0)
    scaled = 0
    for ideal in product(range(4), repeat=4):
        if sum(ideal) >= 4:
            continue
        target, = winners(ideal, "few")
        for j, delta in product(range(4), (-1, 0, 1)):
            actual = [4*v for v in ideal]
            actual[j] += delta
            if min(actual) < 0:
                continue
            assert winners(actual, "scaled", 4) == [target]
            assert ideal[target] == 0
            scaled += 1
    print(checked, "small totals, 625 skewed or empty inputs,", scaled,
          "perturbed reference tests passed")


def factor_fields():
    # Expand the factors with small choice tables. -1 denotes failure.
    outputs = [[-1, 0, 0, 1], [2, 3, 3, 3]]
    left = [int(w in (0, 1)) for slot in outputs for w in slot]
    right = [int(w in (2, 3)) for slot in outputs for w in slot]
    for q, tau in product(range(5), (-1, 1)):
        for a, copies, ref in [(2**q + 3*tau, 2, [1]),
                               (2**q + 6*tau, 4, [0, 1, 1, 1])]:
            field = sum((1 if a > 0 else -1)*ok
                        for _ in range(abs(a)) for ok in ref)
            field -= sum(tau*ok for _ in range(copies) for ok in left)
            assert field == a*sum(ref) - copies*tau*sum(left)
        field = (2**q + tau + sum(2*tau*ok for ok in right)
                 - sum(2*tau*ok for ok in left))
        assert field == 2**q + tau*(2*sum(right)-2*sum(left)+1)
    print("Signed linear factors passed")


if __name__ == "__main__":
    access()
    records()
    rounds()
    descent()
    factor_fields()
