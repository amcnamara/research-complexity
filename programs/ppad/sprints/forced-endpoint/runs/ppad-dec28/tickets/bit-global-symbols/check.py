"""Finite checks of witness counts and explicit skirting arrays."""
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys


def words(n, r):
    return list(product(range(n), repeat=r))


def apart(a, b):
    return all(i != j for i, j in zip(a, b, strict=True))


def size_bound(n, maximum, overrides=None):
    # For a split with largest frequency h, the second largest is at
    # least ceil((l-h)/(n-1)). Constant columns are removed first.
    u = [0, 1]
    opt = {}
    for length in range(2, maximum+1):
        cases = {}
        for h in range((length+n-1)//n, length):
            q = (length-h+n-2)//(n-1)
            cases[h] = (n-1)*u[length-h] + u[length-q]
        value = max(cases.values())
        opt[length] = [(h, (length-h+n-2)//(n-1))
                       for h, val in cases.items() if val == value]
        u.append(min(value, (overrides or {}).get(length, value)))
        assert u[-1] >= u[-2]
    return u, opt


def check_bounds():
    u, case = size_bound(3, 30)
    assert [u[l] for l in [1, 2, 4, 7, 11, 17]] == [1, 3, 15, 57, 171, 537]
    assert u[26] < 3**7 == u[27] and case[27] == [(9, 9)]
    assert u[28] > 3**7
    print("Ternary upper bounds through 28:", u[:29])
    a, _ = size_bound(4, 9)
    b, _ = size_bound(4, 9, {6: 175})
    assert a[6] == 256 and b[9] == 973
    print("Four symbols, raw and sharpened:", a, b)
    for n in range(3, 21):
        u, opt = size_bound(n, n+2)
        assert u[1:n+1] == [n**k for k in range(n)]
        assert u[n+1] == (2*n-1)*n**(n-2)
        assert u[n+2] == n**n and opt[n+2] == [(2, 2)]


def direct(n, r, limit):
    # Compute the full closure of every short subset by literal set inclusion.
    domain = words(n, r)
    box = [sum(1 << i for i, z in enumerate(domain) if apart(d, z)) for d in domain]
    u, _ = size_bound(n, limit)
    maxima = [0]
    for length in range(1, limit+1):
        largest = 0
        for c in combinations(range(len(domain)), length):
            union = 0
            for i in c:
                union |= box[i]
            x = [d for d, mask in enumerate(box) if mask & union == mask]
            largest = max(largest, len(x))
            assert len(x) <= u[length]
        maxima.append(largest)
    print("Direct maxima:", n, r, maxima)


def graph_cover(neighbours):
    # Kuang and Wang, arXiv:2608.13252v1, equation (3).
    for mask in range(1 << len(neighbours)):
        odd = tuple((m & mask).bit_count() % 2 for m in neighbours)
        if all(not (mask >> i & 1 and parity) for i, parity in enumerate(odd)):
            yield tuple(0 if mask >> i & 1 else 2-parity for i, parity in enumerate(odd))


def check_cover(n, r, centres, count):
    assert len(set(centres)) == count
    assert all(len(c) == r and set(c) <= set(range(n)) for c in centres)
    assert all(any(apart(c, z) for c in centres) for z in words(n, r))
    print("Verified cover:", n, r, count)


def examples():
    for r, g, size in [(4, [10, 5, 2, 1], 8),
                       (5, [24, 20, 10, 5, 3], 12),
                       (6, [62, 49, 41, 21, 11, 7], 18)]:
        assert all((m >> j & 1) == (g[j] >> i & 1) and not (m >> i & 1)
                   for i, m in enumerate(g) for j in range(r))
        check_cover(3, r, list(graph_cover(g)), size)
    for n in [3, 4]:
        constants = [(a,)*n for a in range(1, n)]
        units = [tuple(int(j == i) for i in range(n)) for j in range(n)]
        check_cover(n, n, constants + units, 2*n-1)
    # Adriaensen et al., arXiv:2602.01080v1, matrix on p. 5.
    matrix = ["0101332213", "0101332231", "0122013233", "0122012333", "0110103322"]
    check_cover(4, 5, [tuple(map(int, c)) for c in zip(*matrix)], 10)


def lean():
    here = Path(__file__).resolve().parent
    root = next(p for p in here.parents if (p / "GOAL.md").is_file())
    for name in ("Lines", "Boxes"):
        subprocess.run([Path.home()/".elan/bin/lean", "--trust=0",
                        "-DwarningAsError=true", here/(name+".lean")],
                       cwd=root/"lean", check=True)


if __name__ == "__main__":
    check_bounds()
    examples()
    for case in ((3, 2, 5), (3, 3, 5), (4, 2, 6)):
        direct(*case)
    if "--lean" in sys.argv:
        lean()
