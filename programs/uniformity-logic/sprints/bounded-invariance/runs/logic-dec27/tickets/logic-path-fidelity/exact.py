"""Exact disagreement by one half of the graph-permutation list."""
from collections import Counter
from itertools import permutations
from math import factorial, gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "logic-path-density"))
from compiler import Plan, path, queries, relabel, suffix_size, write_word
from encoding import unrank


def inverse(p):
    out = [0]*len(p)
    for i, a in enumerate(p):
        out[a] = i
    return tuple(out)


def involution_graph(u, p, index):
    """One of each transposed pair of matrices. Pad with fixed comparisons."""
    bits = u*u
    sources = {}
    for i in range(bits):
        row, col = divmod(i, u)
        j = p[row]*u+p[col]
        if i >= j:
            continue
        size = 1 << (bits-len(sources)-2)
        if index < size:
            # At (i,j) put 01. Earlier pairs have forced equality.
            g = 0
            for z in range(bits):
                if z in sources:
                    bit = (g >> (z-1-sources[z])) & 1
                elif z == i or z == j:
                    bit = int(z == j)
                else:
                    bit = index & 1
                    index >>= 1
                g = 2*g+bit
            assert index == 0
            return g
        index -= size
        sources[j] = i
    # All earlier pairs are equal. Only zero contributions remain.
    assert 0 <= index < 1 << (bits-len(sources)-1)
    return 0


def exact_pair(u, index):
    half = 1 << (u*u-1)
    rank, z = divmod(index, half)
    p = unrank(u, rank)
    q = inverse(p)
    if p == q:
        g = involution_graph(u, p, z)
    else:
        g = z if p < q else half+z
        p = min(p, q)
    return g, relabel(u, g, p)


def valuation(n):
    """Exponent of 2 in n!."""
    return n-n.bit_count()


def exact(u):
    assert u >= 2
    need = u*u + valuation(u)-1
    l = u
    while valuation(l) < need:
        l += 1
    return Plan(l+2, factorial(u) << (u*u-1), lambda index: exact_pair(u, index))


def unordered(x, y):
    return (x, y) if x < y else (y, x)


def verify(u):
    plan = exact(u)
    full = Counter()
    for p in permutations(range(u)):
        for g in range(1 << (u*u)):
            h = relabel(u, g, p)
            if h != g:
                full[unordered(g, h)] += 1
    pairs = len(full)
    for z in range(plan.slots):
        g, h = plan.pair(z)
        if g != h:
            full[unordered(g, h)] -= 2
    assert all(v == 0 for v in full.values())
    v = plan.vertices
    for z in (0, 1, plan.slots//2, plan.slots-1, factorial(v-2)-1):
        word = write_word(v, z)
        assert queries(v, path(word), exact) == (u, *plan.pair(z % plan.slots))
        assert queries(v, path((2, 1)+word[2:]), exact) is None
    print(f"u={u} exact v={v} slots={plan.slots}, {pairs} distinct nonloop pairs")


def main():
    last = 2
    for u in range(2, 65):
        plan = exact(u)
        t = factorial(u)
        assert gcd(t-1, plan.slots) == 1
        l = plan.vertices-2
        assert plan.vertices > last
        assert factorial(l) % plan.slots == 0 and factorial(l-1) % plan.slots != 0
        k = suffix_size(1 << (u*u))
        assert l > k+1
        last = plan.vertices
    for u in (2, 3, 4):
        verify(u)


if __name__ == "__main__":
    main()
