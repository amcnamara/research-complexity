"""Exact small controls for edit averaging, conditioning, and the graph restriction."""

from fractions import Fraction as Q
from itertools import product


def mean(xs):
    xs = list(xs)
    return Q(sum(xs), len(xs))


def variance_controls():
    # Three one-bit factors. Unedited at zero, replacement at one, edits
    # uniform in {empty, singleton}. A test of the transfer algebra only.
    # The two point laws are ordered, so the local positive gap is zero.
    m, n, w = 3, 2, 2
    tables = first_levels = thresholds = tight = 0
    indices = range(m)
    words = list(product((0, 1), repeat=m))
    for vals in product((0, 1), repeat=len(words)):
        f = dict(zip(words, vals))
        p = mean(1 - y for y in vals)
        vs = 0
        base = 0
        fail = 0
        price = 0
        for i in indices:
            # Each outside draw gives a pair of rejections at local 0,1.
            pairs = [(1 - f[z], 1 - f[z[:i] + (1,) + z[i + 1:]])
                     for z in words if z[i] == 0]
            signed = any(a < b for a, b in pairs)
            price += int(signed)
            fi = [mean(x) for x in zip(*pairs)]
            base += fi[0]
            fail += fi[1]
            v = mean((a - p)**2 for a in fi)
            assert (fi[0] - p)**2 <= 2*v
            vs += v
            first_levels += 1
            max_sq = []
            for draws in product(pairs, repeat=n):
                counts = [sum(x) for x in zip(*draws)]
                edits = counts if signed else counts[:1]
                hits = 0
                misses = 0
                for h in range(1, n + 1):
                    # The cut errors before and after closing upward.
                    bad = int(counts[1] >= h)
                    near = int(max(edits) >= h)
                    assert w * (bad - near) <= int(signed)
                    hits += bad
                    misses += near
                    thresholds += 1
                assert (hits, misses) == (counts[1], max(edits))
                max_sq.append((Q(misses, n) - p)**2)
            assert mean(max_sq) <= 2 * (v + Q(1, 4*n))
        assert vs <= p * (1 - p)
        tight += int(vs == p * (1 - p) and vs > 0)
        # Exact difference in the hidden mixture, without a product assumption.
        assert fail - base == sum(
            ((1 - f[z]) * (2*sum(z) - m) for z in words), Q()) / (2**(m-1))
        assert fail - base <= price
        tables += 1
    assert tight > 0
    print(tables, "tables,", first_levels, "conditional means in pairs,",
          thresholds, "sample thresholds,", tight, "nonconstant variance equalities")


def odd_solutions(permissions):
    """Label marginals of odd subfamilies of a socket list, two labels."""
    result = set()
    for mask in range(1, 1 << len(permissions)):
        if mask.bit_count() % 2:
            result.add(tuple(sum(z[k] for i, z in enumerate(permissions)
                                 if mask & (1 << i)) % 2
                             for k in range(len(permissions[0]))))
    return result


def product_face():
    # Four sockets in a path. The middle link is retained, with label
    # zero on both sides. A feasibility test uses odd coefficients.
    count = 0
    for masks in product(range(4), repeat=4):
        lists = [[a for a in (0, 1) if mask & (1 << a)] for mask in masks]
        tables = [[(a,) for a in lists[0]], [(a, 0) for a in lists[1]],
                  [(0, a) for a in lists[2]], [(a,) for a in lists[3]]]
        joint = any(a[0] == b[0] and b[1] == c[0] and c[1] == d[0]
                    for a, b, c, d in product(*map(odd_solutions, tables)))
        assert joint == bool((masks[0] & masks[1]) and (masks[2] & masks[3]))
        count += 1
    print(count, "connected restrictions")


if __name__ == "__main__":
    variance_controls()
    product_face()
