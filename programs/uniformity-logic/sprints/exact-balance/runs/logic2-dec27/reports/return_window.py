"""Exact controls for the end-window comparison, independent of graph assembly."""
from itertools import product
from math import isqrt


def bits(n):
    return ("".join(u) for u in product("01", repeat=n))


def choose(x):
    p = len(x)
    possible = {x[p-t] for t in range(1, p//2+1) if x[t:] == x[:-t]}
    assert len(possible) <= 1
    return next(iter(possible), "0")


def gap_test():
    cases = 0
    for p in range(1, 13):
        for x in bits(p):
            w = x + choose(x)
            other = x + ("0" if w[-1] == "1" else "1")
            for t in range(1, p//2+1):
                # No possible remaining suffix can match once this prefix fails.
                assert other[t:] != w[:-t]
                cases += 1
    # Extending to the right would be unsafe. The long window 0001
    # ends later on the left, but already ends at the first mismatch on the right.
    assert "00001"[1:5] == "00010"[:4] == "0001"
    return cases


def cheb_scaled(d, v, n):
    # n^d T_d(v/n)
    a, b = 1, v
    for _ in range(d):
        a, b = b, 2*v*b - n*n*a
    return a


def check_filter():
    comparisons = 0
    for n in list(range(1, 40)) + [64, 115, 255]:
        for p in sorted({1, max(1, n//3), n}):
            # An integer degree at least sqrt(n/p) times ln(8n).
            d = isqrt(((8*n).bit_length()**2*n)//p)+1
            norm = cheb_scaled(d, n+p, n)**2
            assert norm >= 2*n*n**(2*d)
            for t in range((p+1)//2, n+1):
                assert 2*n*cheb_scaled(d, n+p-2*t, n)**2 <= norm
                comparisons += 1
    return comparisons


def degree_checks():
    # All pairs through seven, evaluated at their first mismatch. This includes
    # histories too short for the full context and both orientations.
    count = 0
    for n in range(1, 8):
        p = max(1, n//2)
        d = isqrt(((8*n).bit_length()**2*n)//p)+1
        weights = [cheb_scaled(d, n+p-2*t, n)**2 for t in range(n)]
        for a, b in product(bits(n), repeat=2):
            if a == b:
                continue
            i = next(k for k in range(n) if a[k] != b[k])
            if i < p:
                w = a[:i+1]
                def start_count(x):
                    # Count overlapping windows via their ending indices.
                    occ = lambda u: sum(x.startswith(u, j) for j in range(n))
                    return occ(w) - occ("0"+w) - occ("1"+w)
                assert (start_count(a), start_count(b)) == (1, 0)
            else:
                x = a[i-p:i]
                w = x+choose(x)
                left, right = (a, b) if a[i] == w[-1] else (b, a)
                delta = sum(weights[j-i] * (left.startswith(w, j-p) - right.startswith(w, j-p))
                            for j in range(i, n))
                assert 2*delta >= weights[0]
            count += 1
    return count


def strip_checks():
    # All integer totals allowed by the relaxed one-step bounds.
    checked = 0
    for p in range(5, 161):
        allowed = set(range(2*p, 6*p+1))
        points = allowed.copy()
        for _ in range(4):
            points = allowed.intersection(
                y for x in points for z in range(-3, 4)
                for y in (2*x+z, (x+z)//3 if (x+z)%3 == 0 else 0))
        assert not points
        checked += 1
    return checked


if __name__ == "__main__":
    print("shifts", gap_test(), "tails", check_filter(),
          "word pairs", degree_checks(), "gap widths", strip_checks())
