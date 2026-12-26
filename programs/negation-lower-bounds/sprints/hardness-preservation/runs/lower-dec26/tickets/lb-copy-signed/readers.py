"""Check interval search, selection and positive interval tables on small cubes."""
from functools import cache
from itertools import combinations, combinations_with_replacement


def select(length, split, leaf):
    # Count every split, including inactive branches. One NOT per level.
    height = (length - 1).bit_length()
    flags = [True]
    nots = gates = 0
    for level in range(height):
        jumps = [(2*i+1) << (height-1-level) for i in range(len(flags))]
        bits = [bool(split(j)) if j < length else False for j in jumps]
        assert sum(flags) == 1
        right = any([b and f for b, f in zip(bits, flags)])
        left = not right
        nots += 1
        gates += 5*len(flags)  # split, AND, OR tree, direction NOT, two child ANDs
        flags = [f and direction for f in flags for direction in (left, right)]
    assert sum(flags) == sum(flags[:length]) == 1
    answers = [bool(leaf(j)) for j in range(length)]
    gates += 3*len(flags)-1
    assert nots == height and gates <= 16*length
    return any([a and f for a, f in zip(answers, flags)])


def interval():
    checks = 0
    for length in range(1, 66):
        for a in (0, 1, 17, 2**75):
            for rank in range(a, a+3*length+1):
                for bit in (0, 1):
                    answer = select(length, lambda j: 2*rank+bit >= 2*(a+j),
                                    lambda j: 2*rank+bit >= 2*(a+j)+1)
                    assert answer == (bit == 1 or rank >= a+length)
                    checks += 1
    return checks


def rising():
    # Arbitrary increasing ranks, including nonsymmetric ones, on two 2-bit blocks.
    # Each 2-bit seed is conjunction. At the chosen block test all four words.
    count = 0
    for cap in range(1, 4):
        rank = [0]*16
        length = (cap+1)//2

        def fill(i):
            nonlocal count
            if i == 16:
                base = 0
                for shift in (0, 2):
                    a = rank[base]
                    for z in (0, 1, 2):
                        candidate = base | (z << shift)
                        if rank[candidate] >= a+length:
                            base = candidate
                            break
                    else:
                        for z in range(4):
                            x = base | (z << shift)
                            bit = ((x & 3) == 3 or x >> 2 == 3)
                            key = 2*rank[x]+bit
                            got = select(length, lambda j: key >= 2*(a+j),
                                         lambda j: key >= 2*(a+j)+1)
                            assert got == (z == 3)
                        count += 1
                        return
                raise AssertionError("no block found")
            lower = max([rank[i ^ (1 << j)] for j in range(4) if (i >> j) & 1],
                        default=0)
            for value in range(lower, cap):
                rank[i] = value
                fill(i+1)

        fill(0)
    return count


def increasing(m):
    # Build truth tables by nesting their cofactor tables.
    if m == 0:
        return [0, 1]
    old = increasing(m-1)
    return [a | (b << (1 << (m-1))) for a in old for b in old if a & b == a]


def positive():
    tests = 0
    for m in range(1, 5):
        for table in increasing(m):
            for k in range(1, m+1):
                for x in range(1 << m):
                    @cache
                    def clipped(a, removed):
                        live = [1 << i for i in range(m) if not removed >> i & 1]
                        w = (x & ~removed).bit_count()
                        e = k-1-removed.bit_count()
                        val = (table >> (x | removed)) & 1
                        if w == a:
                            for bit in live:
                                assert (w-bool(x & bit) >= a) == (not (x & bit))
                        bottom = (w >= a and val) or w > a
                        votes = ([clipped(a, removed | i) for i in live]
                                 if e else [])
                        got = bottom and (not e or sum(votes) >= len(live)-a)
                        assert got == (w > a+e or (w >= a and val))
                        return got

                    expected = (table >> x) & 1
                    picked = select(m//k+1, lambda j: x.bit_count() >= j*k,
                                    lambda j: clipped(j*k, 0))
                    assert picked == expected
                    tests += 1
    return tests


def merged_weights():
    # Restrict positions, then identify positions within each group.
    checks = 0
    for weights in combinations_with_replacement(range(4), 6):
        for D in range(8):
            def charge(row):
                return max(i for i in range(len(row)+1) if sum(sorted(row)[:i]) <= D)
            original = charge(weights)
            for selected in combinations(range(6), 4):
                a, b, c, d = [weights[i] for i in selected]
                for residual in ((a+b, c, d), (a+c, b+d), (a+b+c+d,)):
                    assert charge(residual) <= original
                    checks += 1
    return checks


if __name__ == "__main__":
    print("interval words", interval())
    print("increasing ranks", rising())
    print("positive group readouts", positive())
    print("residual weight charges", merged_weights())
