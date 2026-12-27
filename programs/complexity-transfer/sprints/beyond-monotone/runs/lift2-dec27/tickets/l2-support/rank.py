"""Small exhaustive checks for the ordered NOT-input test."""
from itertools import combinations, product


def compare(a, override):
    # override contains the producer bits on the forced transcript a.
    tail = 1
    for bit, guess in zip(reversed(override), reversed(a)):
        tail = (bit & tail) if guess else (bit | tail)
    return tail


def sweeps():
    cases = 0
    for k in range(7):
        words = list(product((0, 1), repeat=k))
        for t, a in product(words, repeat=2):
            keep = next((i + 1 for i in range(k) if t[i] != a[i]), k)
            for arbitrary in product((0, 1), repeat=k - keep):
                assert compare(a, t[:keep] + arbitrary) == (t >= a)
                cases += 1
    return cases


def cuts(yes, no):
    chosen = []
    for p in sorted(yes):
        lo = chosen[-1] if chosen else 0
        if any(lo <= n < p for n in no):
            chosen.append(p)
    return chosen


def all_sets():
    # Compare greedy choices to a brute minimum over all 7 possible cuts
    # on ranks 0 to 7. Cache by the family of nonempty intervals.
    width = 8
    sets = [tuple(i for i in range(width) if m >> i & 1) for m in range(1, 1 << width)]
    all_masks = sorted(range(1 << (width - 1)), key=int.bit_count)
    sizes = {}
    count = 0
    for yes, no in product(sets, repeat=2):
        key = tuple(sorted({(1 << p) - (1 << n) for p in yes for n in no if n < p}))
        if key not in sizes:
            sizes[key] = next(m.bit_count() for m in all_masks if all(m & i for i in key))
        chosen = cuts(yes, no)
        assert sizes[key] == len(chosen) <= min(len(yes), len(no), width - 1)
        assert all(not n < p or any(n < a <= p for a in chosen) for n in no for p in yes)
        count += 1
    return count


def example(v=5):
    # K5, one charged vertex (first block), tuples numbered 0,...,15.
    p = 16 * v
    charged = (1 << 16) - 1
    top = (1 << p) - 1
    witness = top ^ charged
    row0 = sum(1 << i for i in range(0, p, 16))
    row1 = row0 << 15
    bits = [1 << i for i in range(16, p) if i % 16]
    bank = sum(bits)
    m = len(bits)
    tie = bank << p

    def transcript(x):
        w = x.bit_count()
        if w <= v:
            return 0
        left = bank if (x & charged or w >= 8 * v) else x & bank
        right = bank if w >= 12 * v else (x & bank if (x & row0) == row0 else 0)
        return (left << p) | right

    # Each input can separately flip *all* guards of either kind.
    for i in range(p):
        outside = [j for j in range(p) if j != i]
        low = sum(1 << j for j in outside[:v])
        assert (transcript(low | (1 << i)) ^ transcript(low)) & tie == tie
        high = sum(1 << j for j in [j for j in outside if j % 16][:12 * v - 1])
        assert (transcript(high | (1 << i)) ^ transcript(high)) & bank == bank

    yes = {transcript(row0), transcript(top), transcript(row1 | bits[0])}
    no = {transcript(0), transcript(witness), transcript((1 << (8 * v + 16)) - (1 << 16))}
    assert yes == no == {0, tie, tie | bank}
    for mask in range(1 << (2 * v)):
        extra = sum(bits[i] for i in range(2 * v) if mask >> i & 1)
        yes.add(transcript(row0 | extra))
        no.add(transcript(extra))
    assert len(yes) >= (1 << (2 * v)) - 1 and len(no) >= 1 << (2 * v - 2)
    assert all(x == 0 or x >= tie for x in yes)
    assert all(y == tie | bank or y <= tie for y in no)
    assert len(cuts(yes, no)) == 2
    return p, 2 * m, len(yes), len(no)


def interval_families():
    """The comparable-pair relation can delete intervals from a product."""
    intervals = [(1 << p) - (1 << n) for p in range(6) for n in range(p)]
    trials = sorted(range(1 << 5), key=int.bit_count)
    for selection in range(1 << len(intervals)):
        chosen = 0
        family = [a for i, a in enumerate(intervals) if selection >> i & 1]
        for a in family:  # increasing right endpoint
            if not a & chosen:
                chosen |= 1 << (a.bit_length() - 1)
        assert all(a & chosen for a in family)
        brute = next(m for m in trials if all(a & m for a in family))
        assert chosen.bit_count() == brute.bit_count()
    return 1 << len(intervals)


def middle(v=5):
    p, w = 16 * v, 8 * v
    top = (1 << p) - 1
    row = sum(1 << i for i in range(0, p, 16))
    charged = (1 << 16) - 1
    prefix = [i for i in range(16, p) if i % 16][:2 * v]
    order = prefix + [0] + [i for i in range(1, p) if i not in prefix]
    allowed = [i for i in range(16, p) if i % 16 and i not in prefix]

    def guard_bits(x):
        size = x.bit_count()
        return top if size > w else (x if size == w else 0)

    def number(x):
        z = guard_bits(x)
        return sum((z >> i & 1) << (p - 1 - j) for j, i in enumerate(order))

    for i, j in product(range(p), repeat=2):
        fill = [a for a in range(p) if a != j and i != a]
        bits = ([] if i == j else [i]) + fill[:w - 1 - int(i != j)]
        x = sum(1 << b for b in bits)
        assert guard_bits(x) == 0 and guard_bits(x | 1 << j) >> i & 1
    end = 0
    for bits in product(range(2), repeat=len(prefix)):
        z = sum(bit << i for bit, i in zip(bits, prefix))

        def pad(x):
            return x | sum(1 << i for i in allowed[:w - x.bit_count()])

        x, y = pad(z | row), pad(z)
        assert x & row == row and not y & charged
        assert x.bit_count() == y.bit_count() == w
        assert end < number(y) < number(x) < top
        # These opposite signs with the same weight are incomparable.
        assert y & ~x and x & ~y
        end = number(x)
    # Under comparability, equal sizes force the same word. Strict changes
    # must start below the middle layer or end above it.
    for a, b in combinations(range(p + 1), 2):
        assert a < w or b > w
    return 1 << len(prefix)


if __name__ == "__main__":
    print("Comparison contexts", sweeps())
    print("Nonempty pairs of rank sets", all_sets())
    print("Ports, NOTs, sampled positive and negative image sizes", example())
    print("Arbitrary interval families", interval_families())
    print("Middle-layer disjoint intervals without comparability", middle())
