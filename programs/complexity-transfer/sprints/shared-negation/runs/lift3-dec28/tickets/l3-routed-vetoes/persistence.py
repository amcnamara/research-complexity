"""Small exact adverse tests for the packet sequence and adaptive calculation."""
from itertools import combinations_with_replacement, product


def thresholds():
    cases = 0
    for size in range(1, 7):
        for pairs in product(((0, 0), (1, 0), (1, 1)), repeat=size):
            a, b = map(sum, zip(*pairs))
            hits = sum(x - y for x, y in pairs)
            for subset in range(1 << size):
                levels = {q for q in range(size) if subset >> q & 1}
                selected = sum(b <= q < a for q in levels)
                assert selected <= hits
                assert selected >= int(b in levels and hits > 0)
                cases += 1
    return cases


def lines():
    cases = 0
    for n in range(1, 10):
        for g in combinations_with_replacement(range(5), n + 1):
            for step in range(1, n + 3):
                counts = [0] * 5
                for p, level in enumerate(g):
                    counts[level] += int(p + step > n or g[p + step] > level)
                assert max(counts) <= step
                cases += 1
    return cases


def targets():
    tested = 0
    for h, k, n in product(range(1, 7), range(1, 4), range(1, 13)):
        u, v = k * h, k * h + 2
        for step in range(1, n + 3):
            q = n // step
            z = q // 2
            choices = [(u - k*i + z, v - k*(h + 1 - i)) for i in range(1, h + 1)]
            covered = [0] * h
            for i, j, p in product(range(1, h + 1), range(1, h + 1), range(n + 1)):
                x, y = u - k*i + p//step, v - k*j
                hot = [(x, y) == t for t in choices]
                for index, hit in enumerate(hot):
                    covered[index] += int(hit)
                over = [x > a or y > b for a, b in choices]
                lower = [x >= a and y >= b for a, b in choices]
                masked = [lo and b for lo, b in zip(lower, over)]
                assert hot == [lo and not b for lo, b in zip(lower, over)]
                assert hot == [lo and not b for lo, b in zip(lower, masked)]
                if any(hot):
                    assert sum(hot) == 1 and sum(over) == h - 1 and not any(masked)
                if p + step <= n:
                    assert u - k*i + (p + step)//step == x + 1
                    assert all(not hit or (x + 1, y) != choices[t]
                               for t, hit in enumerate(hot))
                tested += 1
            assert min(covered) >= 1
            if q:
                terms = 1 + min(h//2, (q - 1 - z)//k)
                assert 2*sum(covered) >= h*step*terms
            else:
                assert sum(covered) == h*(n + 1)
    return tested


def truncated_term(bits, saved):
    """Fresh column addresses depend on prior answers and on individual reads."""
    live = set()
    seen = set()

    def column(j):
        live.add(j)
        return sum(bits[2*j:2*j+2])

    def read(k):
        if k == saved[k//2]:
            seen.add(k)
            if len(seen) == 2:
                return None
            live.add(k//2)
        return bits[k]

    value = column(0)
    first = read(2 + value % 2)
    value += first
    value += column(2 + value % 2)
    second = read(4 + value % 4)
    if second is None:
        return 0, True, None
    assert len(live) <= 3
    return (value + second) % 3, False, min(set(range(4)) - live)


def choices():
    # Coupling for d=4, w=2, two individual reads and two whole columns.
    trials = 0
    for bits in product((0, 1), repeat=8):
        answer, _, _ = truncated_term(bits, (-1,)*4)
        fails = 0
        for indices in product((0, 1), repeat=4):
            saved = [2*j + digit for j, digit in enumerate(indices)]
            output, changed, absent = truncated_term(bits, saved)
            if changed:
                assert output == 0
                fails += 1
            else:
                assert answer == output
            for j in range(4):
                copy = list(bits)
                copy[saved[j]] ^= 1
                other, _, missing = truncated_term(copy, saved)
                assert (output if j == absent else 0) == (other if j == missing else 0)
            trials += 1
        # Even counting both individual addresses gives probability 1/4 here.
        assert fails == 4
    return trials


def cube():
    tested = 0
    for d in range(2, 7):
        signs = 0
        for row in product((0, 1), repeat=2*d):
            power = 0
            for corner in product((0, 1), repeat=d):
                power ^= all(row[2*j + bit] for j, bit in enumerate(corner))
            assert power == all(row[2*j] != row[2*j+1] for j in range(d))
            signs += 1 - 2*power
            tested += 1
        assert signs == 2**(2*d) - 2**(d+1)
    return tested


if __name__ == "__main__":
    for check in (thresholds, lines, targets, choices, cube):
        print(check.__name__, check())
