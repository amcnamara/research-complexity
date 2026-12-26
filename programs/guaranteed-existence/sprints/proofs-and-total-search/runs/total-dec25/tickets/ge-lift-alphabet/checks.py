"""Exact small tests of the alphabet bound and matching substitution."""

from itertools import combinations, permutations, product
from math import comb


def words(n):
    return product(range(2), repeat=n)


def prefix_errors(x, s):
    """All valid labels at a vertex, for an arbitrary prefix assignment."""
    assert len(x) == len(s) >= 1
    bad = set()
    for i, (bit, cur) in enumerate(zip(x, s, strict=True)):
        prev = s[i - 1] if i else 0
        for tag, fault in enumerate(
            (
                prev and not cur,
                bit and not cur,
                cur and not prev and not bit,
                prev and bit,
            )
        ):
            if fault:
                bad.add((i, tag))
    if not s[-1]:
        bad.add((len(s), 0))
    return bad


def prefixes(x):
    return tuple(int(any(x[:j])) for j in range(1, len(x) + 1))


def dense():
    # In a collision only the two edge bits are needed, regardless of other edges.
    paths = 0
    for n in range(2, 10):
        for i, j in combinations(range(n), 2):
            x = [int(k in (i, j)) for k in range(n)]
            for s in words(n):
                paths += 1
                lo, hi = i, j - 1
                seen = {lo, hi}
                if not s[lo]:
                    label = (lo, 1)
                elif s[hi]:
                    label = (j, 3)
                else:
                    while hi - lo > 1:
                        mid = (lo + hi) // 2
                        seen.add(mid)
                        if s[mid]:
                            lo = mid
                        else:
                            hi = mid
                    assert hi == lo + 1
                    label = (hi, 0)
                assert label in prefix_errors(x, s)
                assert 2 + len(seen) <= 4 + (n - 1).bit_length()
    sums = 0
    for p in (2, 3, 4):
        holes = range(p - 1)
        for x in words(p * (p - 1)):
            sums += 1
            total = 0
            for i in range(p):
                row = x[i * (p - 1) : (i + 1) * (p - 1)]
                for chosen in permutations(holes, i):
                    if all(x[u * (p - 1) + v] for u, v in enumerate(chosen)):
                        total += 1 - sum(row) + sum(row[v] for v in chosen)
            assert total == 1
    return paths, sums


def mod_two():
    """Evaluate the characteristic-two coefficient list on every local word."""
    count = 0
    for d in range(1, 7):
        for word in words(2 * d):
            count += 1
            x, s = word[:d], word[d:]
            bad = prefix_errors(x, s)
            total = 1 - s[-1]
            if total:
                assert (d, 0) in bad
            for i, bit in enumerate(x):
                prev = s[i - 1] if i else 0
                value = s[i] - prev - bit
                if value:
                    assert any(pos == i for pos, _ in bad)
                total += value % 2
            assert (total + sum(x)) % 2 == 1
    return count


def supports():
    # First a of c incident pigeons are anchored at the hole in question.
    total = good = breaks_without_routing = max_width = 0
    for c in range(1, 4):
        for a in range(min(c, 2) + 1):
            for extra in product(range(3), repeat=a):
                links = c - a + sum(extra)
                width = c + sum(extra) + links
                max_width = max(max_width, width)
                assert links <= 5 and width <= 12
                for bits in words(width):
                    total += 1
                    inc, tail = bits[:c], bits[c : c + sum(extra)]
                    t = bits[c + sum(extra) :]
                    start = 0
                    anchors_ok = True
                    for bit, k in zip(inc[:a], extra, strict=True):
                        anchors_ok &= bit + sum(tail[start : start + k]) == 1
                        start += k
                    hole_ok = sum(inc) <= 1
                    parity_ok = (sum(t) + a) % 2 == 1
                    vacancy = int(not any(inc))
                    masks = inc[a:] + tail
                    ports = [vacancy] + [b ^ z for b, z in zip(t, masks, strict=True)]
                    if len(ports) % 2:
                        ports.append(0)
                    assert len(ports) in (2, 4, 6)
                    free = [i for i, selected in enumerate(ports) if not selected]
                    pairs = set(zip(free[::2], free[1::2], strict=False))
                    hole = inc + (vacancy,)
                    errors = bool(prefix_errors(hole, prefixes(hole)))
                    assert errors == (not hole_ok)
                    for i, selected in enumerate(ports):
                        star = (selected,) + tuple(
                            int((min(i, j), max(i, j)) in pairs)
                            for j in range(len(ports))
                            if j != i
                        )
                        errors |= bool(prefix_errors(star, prefixes(star)))
                    if anchors_ok and hole_ok:
                        assert (sum(ports) % 2 == 0) == parity_ok
                        assert errors == (not parity_ok)
                        if parity_ok:
                            good += 1
                            breaks_without_routing += (vacancy + sum(t)) % 2
                    if errors:
                        assert not (anchors_ok and hole_ok and parity_ok)
    assert breaks_without_routing > 0 and max_width == 12
    return total, good, breaks_without_routing, max_width


def parity_weights():
    # K5 with an extra parallel edge. Balanced cut threshold six.
    edges = list(combinations(range(5), 2)) + [(0, 1)]
    stars = [sum(1 << j for j, e in enumerate(edges) if i in e) for i in range(5)]
    cuts = [x ^ y for x, y in combinations(stars, 2)]
    cap = min(x.bit_count() for x in cuts)
    assert cap == 6
    charge = (1, 0, 0, 0, 0)
    size = 1 << len(edges)
    signs = [(-1) ** b for b in charge]
    weights = []
    for word in range(size):
        value = 1 + sum(
            s * (-1) ** ((star & word).bit_count())
            for s, star in zip(signs, stars, strict=True)
        )
        weights.append(value * pow(size, -1, 3) % 3)
    assert sum(weights) % 3 == 1
    checks = 0
    for star, b in zip(stars, charge, strict=True):
        other = [1 << j for j in range(len(edges)) if not (1 << j) & star]
        for count in range(cap - star.bit_count()):
            for extra in combinations(other, count):
                support = star | sum(extra)
                cells = {}
                for word, weight in enumerate(weights):
                    if (star & word).bit_count() % 2 != b:
                        key = word & support
                        cells[key] = cells.get(key, 0) + weight
                assert len(cells) == 2 ** (support.bit_count() - 1)
                assert all(value % 3 == 0 for value in cells.values())
                checks += len(cells)
    return checks


def binary():
    # Two logical coordinates, each parity of two binary Index reads.
    # Exhaust all ternary multilinear polynomials with top coefficient one.
    masks = list(product(range(4), repeat=2))
    gram = []
    tests = 0
    for c in masks:
        row = []
        for a in masks:
            z, w = ((i & j).bit_count() % 2 for i, j in zip(c, a, strict=True))
            value = (-1) ** (z + w)
            row.append(value)
            for const, lin1, lin2 in product(range(3), repeat=3):
                diff = 0
                for u, v in words(2):
                    left, right = z ^ u, w ^ v
                    diff += (-1) ** (u + v) * (
                        const + lin1 * left + lin2 * right + left * right
                    )
                assert (value - diff) % 3 == 0
                tests += 1
        gram.append(row)
    for i, first in enumerate(gram):
        for j, second in enumerate(gram):
            assert sum(a * b for a, b in zip(first, second, strict=True)) == 16 * (
                i == j
            )
    for n in range(1, 9):
        for w in range(1, min(n, 3) + 1):
            for d, m in product(range(n + 1), range(2, 9)):
                rank = sum(comb(n - w, j) * (m - 1) ** j for j in range(n - d + 1))
                tail = sum(
                    comb(n - w, j) * (m - 1) ** (n - w - j)
                    for j in range(max(d - w, 0), n - w + 1)
                )
                assert rank == tail
    return tests


if __name__ == "__main__":
    print("Collision paths and injection sums", dense())
    print("Mod-two local identities", mod_two())
    print("Local words, legal cases, failures without masks, max support", supports())
    print("Ternary parity witness cells", parity_weights())
    print("Binary difference evaluations", binary())
