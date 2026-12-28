"""Small combinatorial checks. No machine is simulated and no MCSP labels are inferred."""
from itertools import combinations, product


def parity(c, x):
    return (c & x).bit_count() % 2


def measured(rows, x):
    return sum(parity(a, x) << i for i, a in enumerate(rows))


def paired(left, h):
    return left | (((1 << h)-1 ^ left) << h)


def class_schedule():
    # One row of four bits. Abstract negative targets are the opposite-pair words.
    profile = [x for x in range(16) if x.bit_count() == 2]
    targets = [paired(t, 2) for t in range(4)]
    schedule = {x: [t for t in targets if t != x] + ([x] if x in targets else [])
                for x in profile}
    hist, off = [0]*5, 0
    for root, l, r in product(range(16), repeat=3):
        def leaf(x):
            bit = parity(root, x)
            return bit, parity((l, r)[bit], x)
        wanted = {leaf(x): x for x in targets}
        # Every assignment is a single actual location in that input's order.
        cut = {x: schedule[x].index(wanted.get(leaf(x), targets[0])) for x in profile}
        hits = 0
        for y in targets:
            if schedule[y][cut[y]] != y:
                continue
            assert cut[y] == len(schedule[y])-1
            hits += 1
            for x in profile:
                if leaf(x) == leaf(y):
                    assert schedule[x][cut[x]] == y
                    off += x not in targets
        assert hits == len(wanted)
        hist[hits] += 1
    print("adaptive schedules by hit count", hist, "off-list checks", off)


def matrix_average():
    # Test the ordered-pair expectation on every nonempty subset of four words.
    cases = sharp = 0
    domain = [paired(t, 2) for t in range(4)]
    for b in range(4):
        for k in range(1, 5):
            for words in combinations(domain, k):
                best = collisions = 0
                for a in product(range(16), repeat=b):
                    out = [measured(a, x) for x in words]
                    best = max(best, len(set(out)))
                    collisions += sum(out.count(t) for t in out)
                assert collisions * 2**b == (k * 2**b + k*(k-1)) * 16**b
                assert best * (2**b + k-1) >= k * 2**b
                sharp += best * (2**b + k-1) == k * 2**b
                cases += 1
    print("matrix averages", cases, "equality", sharp)


def dense():
    # Each of the three nonzero two-bit patterns occurs on two unlabelled pairs.
    codes = [1, 2, 3, 1, 2, 3]
    rows = []
    for j in range(2):
        half = sum(1 << i for i, code in enumerate(codes, start=2) if code >> j & 1)
        rows.append((1 << j) | half | half << 8)
    checks = 0
    for u in range(256):
        x = paired(u, 8)
        assert x.bit_count() == 8 and measured(rows, x) == u % 4
        for a in (rows[0], rows[1], rows[0] ^ rows[1]):
            for pin in range(16):
                # Use two untouched pairs away from both literal labels.
                available = [i for i in range(2, 8) if pin % 8 != i]
                src = next(i for i in available if a >> i & 1)
                dst = next(i for i in available if not (a >> i & 1))
                one = src if x >> src & 1 else src+8
                zero = dst+8 if x >> dst & 1 else dst
                y = x ^ (1 << one) ^ (1 << zero)
                assert y.bit_count() == 8 and ((x ^ y) & (3 | 1 << pin)) == 0
                assert parity(a, x) != parity(a, y)
                checks += 1
    print("dense rows", rows, "pin-preserving swaps", checks)


def local_protocol():
    cases = mixed = 0
    for subset in range(1 << 16):
        targets = [x for x in range(16) if subset >> x & 1]
        # Two packets, each named by an index into a private description
        # of the chosen subset. Index -1 is a missing local projection.
        names = [{(y >> shift) & 3: j for j, y in enumerate(targets)}
                 for shift in (0, 2)]
        for x in range(16):
            lo, hi = (d.get(x >> (2*j) & 3, -1) for j, d in enumerate(names))
            accept = False
            if min(lo, hi) >= 0:
                recovered = (targets[lo] & 3) | (targets[hi] & 12)
                assert recovered == x
                accept = recovered in targets
                mixed += not accept
            assert accept == bool(subset >> x & 1)
            cases += 1
    print("local protocol inputs", cases, "full check essential", mixed)


if __name__ == "__main__":
    class_schedule()
    matrix_average()
    dense()
    local_protocol()
