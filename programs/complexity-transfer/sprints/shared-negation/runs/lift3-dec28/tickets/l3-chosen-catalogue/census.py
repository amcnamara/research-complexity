"""Exhaustive checks of the unmarked count, recovery and common bin tests."""
from itertools import product


# Two socket cycles (shortened to pairs), each end can also use its link.
# Each socket has three raw legal permission bits. Two select cycle-only,
# one selects the link. This includes empty and incompatible lists.
VERTICES = range(4)
EDGE = [1, 2]  # XOR gives the opposite endpoint


def evaluate(mask):
    raw = [mask >> (3 * i) & 7 for i in VERTICES]
    roles = [[s for s, val in [(1, x & 3), (3, x & 4)] if val] for x in raw]
    req = [sum(a for a in EDGE if any(s & a for s in choices)) for choices in roles]
    reach = [1 << i for i in VERTICES]
    misses = [15 ^ r for r in reach]
    live = [bool(choices) for choices in roles]
    for _ in VERTICES:
        old = reach[:]
        old_m = misses[:]
        old_l = live[:]
        for i in VERTICES:
            succ = False
            new_m = 0
            for s in roles[i]:
                tmp = 15
                ok = True
                for a in EDGE:
                    if s & a:
                        if req[i ^ a] & a:
                            reach[i] |= old[i ^ a]
                        tmp &= old_m[i ^ a]
                        ok = ok and old_l[i ^ a] and bool(req[i ^ a] & a)
                succ = succ or ok
                new_m |= tmp
            misses[i] &= new_m
            live[i] = succ
    # With a conflict the role-by-role pruning can retain *different*
    # roles at different stages. Only use the live value in clean components.
    bad, scores, clean_count = 0, [0] * 4, 0
    for i, r in enumerate(reach):
        part = [j for j in VERTICES if r >> j & 1]
        assert all(reach[j] == r for j in part)
        if any(len(roles[j]) > 1 for j in part):
            bad |= 1 << i
            scores[i] = 5
        elif live[i]:
            clean_count += 1
            assert all(live[j] and misses[j] == (15 ^ r) for j in part)
            assert all(all(r >> (j ^ a) & 1 for a in EDGE if a & req[j]) for j in part)
            # This shape-dependent test reverses its preference on different shapes.
            order = part if min(part) == 0 else part[::-1]
            scores[i] = 1 + sum(raw[j].bit_count() for j in order[:2])
        else:
            assert not any(live[j] for j in part)
    tests = []
    misses_small = 0
    for b in (2, 3, 4):
        for d in range(6):
            test = sum(1 << i for i in VERTICES
                       if reach[i].bit_count() >= b and
                       ((bad >> i) & 1 if not d else scores[i] >= d))
            tests.append(test)
            k = test.bit_count() // b
            for i, r in enumerate(reach):
                neg = (test | r).bit_count() >= (k + 1) * b
                if r.bit_count() >= b:
                    assert neg == (not (test >> i) & 1)
                elif not neg:
                    misses_small += 1
    return tests, clean_count, misses_small


def unmarked():
    states = [evaluate(x) for x in range(4096)]
    pairs = 0
    for x, (tests, _, _) in enumerate(states):
        for bit in range(12):
            if x >> bit & 1:
                continue
            later = states[x | 1 << bit][0]
            assert all((a | b) == b for a, b in zip(tests, later))
            pairs += 1
    clean = sum(s[1] for s in states)
    small = sum(s[2] for s in states)
    assert small > 0
    return pairs, clean, small


def choices():
    # At a true index, lower and upper one-sided certificates take l,b.
    # Every sign outside the tested index is allowed to be adversarial.
    bins = tests = 0
    for w in (1, 2, 4, 8):
        for n, j, sign, cert in product(range(13), range(4), range(2), range(2)):
            low = sign & cert
            high = sign | (not cert)
            s = j + n // w
            suffix = w - 1 if low else n % w if high else 0
            assert (low or (high and sign and w * (s - j) + suffix == n)) == sign
            for a in range(0, 5 + 12 // w):
                for wrong in (0, 1):
                    lower = s > a or (s == a and low)
                    upper = s > a or (s == a and high)
                    if sign and s >= a:
                        assert upper and (not cert or lower)
                    if not sign and s <= a:
                        assert not lower and (not cert or not upper)
                    bins += 1
                    # The raw templates can be wrong off their own index.
                    raw = n + w * j
                    for left in range(max(0, raw - w), raw + 2):
                        right = left + w - 1
                        pos = any(j >= i and n >= left - w * i and
                                  (low if i == j else wrong) for i in range(4))
                        neg = all(j > i or n > right - w * i or
                                  (high if i == j else wrong) for i in range(4))
                        if sign and raw >= left:
                            assert neg and (not cert or pos)
                        if not sign and raw <= right:
                            assert not pos and (not cert or not neg)
                        tests += 1
    return bins, tests


if __name__ == "__main__":
    print("one-bit tests, clean roots, missed small complements", unmarked())
    print("coarse bins and raw intervals", choices())
