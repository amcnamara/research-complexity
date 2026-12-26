"""Pointwise tests for a target independent of the last p bits."""

from itertools import product

from profile import ceildiv, menus, optimum


def clipped(r, p, ends):
    """First compute the full menu directly by checking all dummy weights."""
    full = []
    for start in range(r + p):
        stop = start
        for last in range(start + 1, r + p + 1):
            for t in range(p + 1):
                left, right = max(0, start - t), min(r, last - t)
                if left < right and ends[left] < right:
                    break
            else:
                stop = last
                continue
            break
        assert stop > start
        full.append(stop)
    return optimum(full)


def translated_cuts(limit):
    count = extrema = 0
    for r in range(1, limit + 1):
        for p in range(r + 2):
            charges = {}
            for ends in menus(r):
                count += 1
                k = clipped(r, p, ends)
                # A missing active interval [a,b] requires a cut after
                # some position in [a+t,b-1+t]. Here a,b are one-based.
                missing = [(i + 1, b) for i, e in enumerate(ends)
                           for b in range(e + 1, r + 1)]
                intervals = {(b - 1 + t, a + t) for a, b in missing
                             for t in range(p + 1)}
                if p >= r:
                    for length in {b - a + 1 for a, b in missing}:
                        starts = {l for h, l in intervals if h - l + 2 == length}
                        assert len(starts) == max(starts) - min(starts) + 1
                cuts = []
                for right, left in sorted(intervals):
                    if not cuts or cuts[-1] < left:
                        cuts.append(right)
                assert k == 1 + len(cuts)
                if missing:
                    d = min(b - a for a, b in missing)
                    charges.setdefault(d, []).append(k)
                else:
                    assert k == 1
            for d, costs in charges.items():
                assert min(costs) == 1 + ceildiv(p + 1, d)
                assert max(costs) == ceildiv(r + p, d)
                extrema += 1
    print("padded menus", count, "extrema pairs", extrema)


def translated(r, p, u, v):
    """Every monotone response on a prefix chain is a threshold, constants included."""
    shifts = answers = 0
    for k in range(r + 1):
        # cut = p+1 is constant false. Check even the two possible labels at k=0.
        admissible = [(cut, bit) for cut, bit in product(range(p + 2), (False, True))
                      if (not bit or u - k >= cut) and (bit or v - k < cut)]
        for t in range(p + 1):
            for a in range(1, r + p + 1):
                if not a <= k + t <= a + v - u:
                    continue
                wires = [t >= a + i - u for i in range(1, p + 1)]
                s = sum(wires)
                assert wires == [True] * s + [False] * (p - s)
                assert s == min(p, max(0, t + u - a))
                assert u <= k + s <= v
                if t == 0:
                    assert s == u - a
                shifts += 1
                for cut, bit in admissible:
                    assert (s >= cut) == bit
                    answers += 1
    return shifts, answers


def lift(r, p, u, v):
    count = 0
    for k, t in product(range(r + 1), range(p + 1)):
        if not u <= k + t <= v:
            continue
        for bit in range(1 + (k > 0)):
            # Evaluate every combination of answers on uncertified active windows.
            choices = [(bit,) if i <= k <= i + v - u else (0, 1)
                       for i in range(1, r + 1)]
            for bits in product(*choices):
                result = any(k >= i and t >= u - i and b
                             for i, b in enumerate(bits, start=1))
                assert result == bit
                count += 1
    return count


def outside():
    # Two active bits and three ignored bits. Both controls are increasing.
    for low, high, target, candidate in [
        (1, 3, all, lambda x, y: all(x) and any(y)),
        (2, 4, any, lambda x, y: any(x) or all(y)),
    ]:
        failures = [bits for bits in product((0, 1), repeat=5)
                    if low <= sum(bits) <= high
                    and target(bits[:2]) != candidate(bits[:2], bits[2:])]
        assert len(failures) == 1 and sum(failures[0]) == low + 1
        print("outside", (low, high), "interior failure", "".join(map(str, failures[0])))


def root_bound():
    """Test the last width avoiding an arbitrary exclusion, and its successor."""
    trials = 0
    for w in range(4, 1025):
        q_edges = w * (w - 1) // 2
        k = (w + 1) // 2
        first = k * (k - 1) // 2
        span = q_edges - first + 1
        for excluded in range(span.bit_length()):
            last = (span - 1) // (1 << excluded)
            if last:
                assert (ceildiv(span, last) - 1).bit_length() > excluded
            assert (ceildiv(span, last + 1) - 1).bit_length() <= excluded
            trials += 1
    print("root width boundaries", trials)


def main():
    translated_cuts(7)
    pairs = shifts = answers = lifts = 0
    for r in range(1, 7):
        for p in range(r, 10):
            for u in range(r, p + 1):
                for v in range(u, p + 1):
                    s, a = translated(r, p, u, v)
                    pairs += 1
                    shifts += s
                    answers += a
                    lifts += lift(r, p, u, v)
    print("layer pairs", pairs, "shifts", shifts, "chain responses", answers)
    print("guarded local answer lists", lifts)
    outside()
    root_bound()


if __name__ == "__main__":
    main()
