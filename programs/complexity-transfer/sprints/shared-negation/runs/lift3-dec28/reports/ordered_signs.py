"""Finite controls for the supervisor note on signs in transcript order."""
from itertools import product, combinations


def compare(actual, threshold, width, garbage):
    """Read cut producers correctly up to and including the first disagreement."""
    tail = 1
    wrong = False
    path = []
    for i in reversed(range(width)):
        c = ((garbage if wrong else actual) >> i) & 1
        b = 1 - ((threshold >> i) & 1)
        path.append((c, b))
        wrong |= c == b
    for c, b in reversed(path):
        tail = (c & b) | ((c | b) & tail)
    return tail


def cuts():
    count = 0
    for width in range(1, 6):
        for r, a, junk in product(range(1 << width), repeat=3):
            assert compare(r, a, width, junk) == (r >= a)
            count += 1
    return count


def tables():
    count = 0
    for k in range(4):
        limit = 2 << k
        for mask in range(1, 1 << limit):
            ranks = [x for x in range(limit) if mask >> x & 1]
            starts = [0] + [y for x, y in zip(ranks, ranks[1:]) if x % 2 and not y % 2]
            h = (len(starts)-1).bit_length()
            assert h <= k
            # Each terminal stores the least positive rank, or the largest odd
            # word if the segment contains no positive. Repeat the last segment.
            ends = starts[1:] + [limit]
            pivots = [min((x for x in ranks if x % 2 and a <= x < b), default=limit-1)
                      for a, b in zip(starts, ends)]
            while len(starts) < 1 << h:
                starts.append(starts[-1])
                pivots.append(pivots[-1])
            for r in ranks:
                i = 0
                for j in reversed(range(h)):
                    mid = i + (1 << j)
                    if compare(r, starts[mid], k+1, mask):
                        i = mid
                assert compare(r, pivots[i], k+1, mask) == r % 2
                count += 1
    return count


def boundary():
    """All two-group cuts of K5 and all choices of the conflicting edge."""
    edges = list(combinations(range(5), 2))
    cases = 0
    for mask in range(1, 16):
        cross = [(a, b) for a, b in edges if (mask >> a ^ mask >> b) & 1]
        d = 2 * len(cross)
        for clash in cross:
            u, v = clash
            # The charge is at 0. Move it to u along the direct edge if needed.
            def table(e, a):
                return int(e == (0, u)) ^ (a if e == clash else 0)

            inc = [(z, e) for e in cross for z in e if e != clash]
            for rank in range(d-1):
                free = set(inc[:rank])
                dims = 0
                for z in range(5):
                    star = [e for e in edges if z in e]
                    rows = []
                    for word in product(range(2), repeat=4):
                        allowed = all((z, e) in free or bit == int(e == clash and z == u)
                                      for e, bit in zip(star, word) if e in cross)
                        if allowed:
                            assert sum(table(e, a) for e, a in zip(star, word)) % 2 == (z == 0)
                            rows.append(tuple(a for e, a in zip(star, word) if e in cross))
                    dims += len(set(rows)).bit_length()-1
                assert dims == rank
                cases += 1
    return cases


if __name__ == "__main__":
    print(cuts(), "adversarial comparisons")
    print(tables(), "labelled rank checks")
    print(boundary(), "negative ranks on two-group cuts of K5")
