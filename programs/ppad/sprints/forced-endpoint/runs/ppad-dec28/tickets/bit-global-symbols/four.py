"""Finite capacity bounds for four symbols. No covering minimum as input."""
from functools import cache
from itertools import combinations_with_replacement, product

from fibres import partitions


def columns(prefix=()):
    if len(prefix) == 6:
        yield prefix
    else:
        for a in range(min(4, max(prefix, default=-1)+2)):
            if prefix.count(a) < 2:
                yield from columns(prefix + (a,))


def six_rows():
    domain = list(product(range(4), repeat=4))
    boxes = {w: sum(1 << j for j, z in enumerate(domain)
                    if all(u != v for u, v in zip(w, z))) for w in domain}
    cols = list(columns())
    assert len(cols) == 60
    cases = best = 0
    for first in [(0, 0, 1, 1, 2, 2), (0, 0, 1, 1, 2, 3)]:
        for rest in combinations_with_replacement(cols, 3):
            union = 0
            for row in zip(first, *rest, strict=True):
                union |= boxes[row]
            cases += 1
            best = max(best, sum(b & union == b for b in boxes.values()))
    assert (cases, best) == (75640, 88)
    print("Six rows, cases and maximum:", cases, best)


@cache
def full_bound(r, d):
    # The bit length is the ceiling of log_2(r^512).
    a = (r**512-1).bit_length()
    b = 1024*d
    return min(a, b), b


def refine(r, caps, d):
    for _ in range(8):
        if r == 0:
            break
        before = r
        a, b = full_bound(r, d)
        for j in range(2, len(caps)+1):
            denom = a*j+4*(j-1)*(b-a)
            r = min(r, 4*b*sum(caps[:j])//denom)
        if r == before:
            break
    return r


def bounds(k, maximum):
    # Conditional throughout on m < C_4(k).
    D = k+3
    A = [[[0]*(m+1) for _ in range(D+1)] for m in range(maximum+1)]
    A[1][0] = [1, 1]
    for m in range(2, maximum+1):
        for d in range(D, 0, -1):
            f = A[m][d]
            for h in range(1, m):
                f[h] = max(f[h-1], A[m][d+1][h] if d < D else 0)
                if 4*h < m:
                    continue

                def child(size):
                    return A[size][d-1][h] if size > h else A[size][0][-1]

                splits = list(partitions(m, 4, h))
                # First split on a column attaining h.
                cap = max(3*child(m-h)+child(m-v[1]) for v in splits if v[0] == h)
                if d < D:
                    cap = min(cap, 4**d-(3**d if d == k else 0))
                if (m, d, h) == (6, 4, 2):
                    cap = min(cap, 88)
                # Second split on a column with least full-line fraction.
                for v in splits:
                    caps = sorted(child(m-x) for x in v)
                    r = min(cap, 3*caps[0]+caps[1])
                    if r > f[h]:
                        f[h] = max(f[h], refine(r, caps, d))
                    if f[h] >= cap:
                        break
            f[m] = f[m-1]
        A[m][0] = [max(1, s) for s in A[m][1]]
    return [row[0][-1] for row in A]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check")
    six_rows()
    for k, through in [(6, 15), (7, 20)]:
        counts = bounds(k, through+1)
        print("Length and upper counts:", k, counts)
        assert max(counts[:through+1]) < 4**k <= counts[through+1]
