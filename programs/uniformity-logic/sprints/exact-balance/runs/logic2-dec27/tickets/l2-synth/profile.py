"""Finite falsification tests for fixed-length messages on promised unary sums."""
from itertools import combinations, product
from math import isqrt


def width(labels):
    return (labels - 1).bit_length()


def first_return(word):
    """First second prefix indistinguishable on ALL legal common continuations."""
    for j in range(1, len(word) + 1):
        for i in range(j):
            if word[i:i + len(word) - j] == word[j:]:
                return j, i
    raise AssertionError("empty tail did not match")


def endpoints(ones, upper):
    """Piecewise constant minimum label count, computed by sparsely aligning ones.

    Shift a suffix ending at M to every possible earlier copy. If it contains
    a one, its last one aligns to an earlier one with room for the trailing
    zeros. Each such alignment ceases to fit at its next gap. Suffixes of
    zeros alone use an earlier run or overlap the terminal run by shifting 1.
    """
    assert all(a < b for a, b in zip(ones, ones[1:]))
    out = {0: 1}
    if not ones:
        return out
    max_zero = ones[0]
    for j, here in enumerate(ones):
        stop = ones[j+1] if j+1 < len(ones) else upper + 1
        options = {}
        for i in range(j):
            gap = ones[i+1] - ones[i]
            max_zero = max(max_zero, gap-1)
            left, right = i, j
            while left and ones[left]-ones[left-1] == ones[right]-ones[right-1]:
                left -= 1
                right -= 1
            previous = ones[left-1] if left else -1
            match = here - ones[right] + min(
                ones[left] - previous, ones[right] - ones[right-1])
            options[gap] = max(options.get(gap, 0), match)
        # Decrease the trailing length, activating alignments as they fit.
        best = 0
        starts = {0, max_zero + 1, *options}
        for tail in sorted(starts, reverse=True):
            if here + tail < stop:
                out[here+tail] = here + 1 - (best if best else -(tail > max_zero))
            best = max(best, options.get(tail, 0))
    return out


def exhaustive():
    total = merges = 0
    for length in range(1, 12):
        for word in product((0, 1), repeat=length):
            total += 1
            events = endpoints([i for i, value in enumerate(word) if value], length-1)
            current = None
            for end in range(length):
                current = events.get(end, current)
                count, entry = first_return(word[:end+1])
                assert current == count

            def label(n):
                return n if n < count else entry + (n-entry) % (count-entry)

            assert all(word[label(i)] == word[i] for i in range(length))
            for x in range(length):
                for y in range(length-x):
                    assert label(label(x) + label(y)) == label(x+y)
                    merges += 1
    print("Boolean tables", total, "merges", merges)


def sizes(d, last, extras=()):
    return sorted(d * s * s for s in [*range(2, last+1, 2), *extras])


def compare(scale, last, extras):
    horizon = scale * last ** 2
    easy = endpoints(sizes(scale, last), horizon)
    changed = endpoints(sizes(scale, last, extras), horizon)
    starts = sorted(easy.keys() | changed.keys())
    different = 0
    for m in starts:
        if m in easy:
            a = easy[m]
        if m in changed:
            b = changed[m]
        if width(a) != width(b):
            return m, a, b
        different += a != b
    return None, len(starts), different


def dyadic():
    d = 262  # numerical scale test, independent of the graph compiler
    optional = range(145, 160, 2)
    families = intervals = changed = 0
    for size in range(len(optional)+1):
        for extras in combinations(optional, size):
            fail, count, distinct = compare(d, 170, extras)
            assert fail is None, (extras, fail, count, distinct)
            families += 1
            intervals += count
            changed += distinct
    print("dyadic families", families, "intervals", intervals,
          "different exact counts", changed, "through", d*170**2)
    # Remove only the interior-window requirement.
    for odd in range(129, 145, 2):
        result = compare(d, 170, (odd,))
        if result[0] is not None:
            print("outside window, root", odd, "first failure (M, easy, changed)", result)
            break
    else:
        for odd in range(245, 267, 2):
            result = compare(d, 270, (odd,))
            if result[0] is not None:
                print("outside window, root", odd, "first failure (M, easy, changed)", result)
                break
        else:
            raise AssertionError("negative control did not fail")


def precision():
    tests = 0
    for d in (262, 518, 1030):
        for s in range(145, 160, 2):
            m = d*s*s
            last = d*(s-1)**2
            gap = 4*d*(s-4)
            for bit in (False, True):
                positives = sizes(d, s, (s,) if bit else ())
                events = endpoints(positives, m)
                count = events[max(events)]
                if bit:
                    assert count > last
                else:
                    assert count == last + 1 - gap
                for estimate in (count-isqrt(m), count+isqrt(m)):
                    assert (2*estimate > 2*last+1-gap) == bit
                    tests += 1
    print("precision endpoints", tests)


def padding():
    tests = 0
    for degree in (2, 3, 5, 8, 16, 32, 128):
        for h in range(7, 32):
            base = 2**h
            lo, hi = base, 2*base
            while lo < hi:
                mid = (lo+hi) // 2
                if 8*mid**degree > 9*base**degree:
                    hi = mid
                else:
                    lo = mid + 1
            if 5*(lo+2)**degree < 6*base**degree:
                break
        else:
            raise AssertionError("test range for header too short")
        for length in range(7):
            for y in range(2**length):
                j = (lo << (length+1)) + 2*y + 1
                s = (j+2)**degree + 2*(j+2)
                unit = 1 << (degree*(h+length+1))
                assert s % 2 and s >= 128 and 9*unit < 8*s < 10*unit
                assert bin(j)[2:][h+1:-1] == (bin(2**length + y)[3:])
                tests += 1
    print("timer headers", tests)


if __name__ == "__main__":
    exhaustive()
    dyadic()
    precision()
    padding()
