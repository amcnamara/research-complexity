"""Exact formal complementarity certificates, including rational coefficients."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def combine(*polys):
    result = Counter()
    for scale, poly in polys:
        for mask, v in poly.items():
            result[mask] += scale*v
    return {mask: v for mask, v in result.items() if v}


def pivot(poly, used):
    """Keys are strings over * (free), 0 (negative), 1 (positive)."""
    if not poly:
        return []
    assert len(next(iter(poly))) > 0, "nonzero constant at a valid restriction"
    buckets = {k: {} for k in "*01"}
    for word, v in poly.items():
        buckets[word[0]][word[1:]] = v
    choice = min(buckets, key=lambda k: len(buckets[k]))
    used[choice] += 1
    a, b, c = (buckets[k] for k in "*01")
    sign = -1 if choice == "*" else 1
    result = [(0, "*"+w, sign*v) for w, v in buckets[choice].items()]
    left = combine((1, a), (1, b))
    right = combine((1, a), (1, c))
    if choice == "*":
        branches = (("0", left), ("1", right))
    elif choice == "0":
        branches = (("*", left), ("1", combine((1, c), (-1, b))))
    else:
        branches = (("*", right), ("0", combine((1, b), (-1, c))))
    for symbol, child in branches:
        result.extend((j+1, symbol+w, v) for j, w, v in pivot(child, used))
    assert len(result) <= len(poly)**2
    return result


def expand(terms):
    raw = Counter()
    for i, w, v in terms:
        assert w[i] == "*"
        for key, sign in (("*", -1), ("0", 1), ("1", 1)):
            raw[w[:i]+key+w[i+1:]] += v*sign
    return combine((1, raw))


def direct(n, used):
    # On three rows and two holes or fewer, split all full assignments
    # by a symmetric nonintegral weight on each true source.
    m = n+1
    cells = range(m*n)
    lines = [list(range(i*n, (i+1)*n)) for i in range(m)]
    cols = [list(range(j, m*n, n)) for j in range(n)]
    source = ["".join("0" if t in row else "*" for t in cells) for row in lines]
    source += ["".join("1" if t in (x, y) else "*" for t in cells)
               for line in lines+cols for x in line for y in line if x < y]
    poly = Counter({"*"*(m*n): -1})
    for bits in product("01", repeat=m*n):
        board = "".join(bits)
        active = [s for s in source if all(a in ("*", b) for a, b in zip(s, bits))]
        assert active
        # Sum the shares on complete refinements after one half of each
        # bare violation. This exercises both signs after merging.
        poly[board] += sum(Q(1, len(active))-Q(1, 2) for _ in active)
    for s in source:
        poly[s] += Q(1, 2)
    poly = combine((1, poly))
    corrections = pivot(poly, used)
    assert expand(corrections) == poly
    print(f"FPHP {m}x{n} error support={len(poly)} corrections={len(corrections)}")


if __name__ == "__main__":
    used = Counter()
    generators = [(i, w[:i]+"*"+w[i:], 1) for i in range(3)
                  for w in map("".join, product("*01", repeat=2))]
    checked = 0
    for i, (first, second) in enumerate(product(generators, repeat=2)):
        for factor in (Q(-1), Q(1, 3), Q(-4, 7)):
            poly = expand((first, (*second[:2], factor)))
            assert expand(pivot(poly, used)) == poly
            checked += 1
    print(f"generated identities={checked}")
    for n in (1, 2):
        direct(n, used)
    assert set(used) == set("*01")
    print(f"pivot counts={dict(used)}")
