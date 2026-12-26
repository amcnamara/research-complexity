"""Small checks of the one-miss construction and the mask obstruction in pools.md."""

from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cr-common-wire'))
from compiler import Positive
from choice import profile, decide


def subsets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def logical(w):
    k = w//2
    src = Positive(6*w+1)
    tag = 6*w

    def label(side, i, b):
        return 1 << (2*w*side+2*i+b)

    def choose(side):
        prev = {0: 1}
        for i in range(w):
            cur = {}
            for j in range(max(0, k-w+i+1), min(k, i+1)+1):
                terms = []
                for b in (0, 1):
                    if j-b in prev:
                        lit = label(side, i, b).bit_length()+1
                        terms.append(src.add('&', prev[j-b], lit) if i else lit)
                cur[j] = src.fold('|', terms)
            prev = cur
        return prev[k]

    L, R = choose(0), choose(1)
    V = src.add('&', L, R)
    root = src.fold('|', [src.add('&', V, 2+tag)] +
                    [src.add('&', L if i < w else R, 2+4*w+i) for i in range(2*w)])

    def keep(x):
        if x & (1 << tag):
            return not all(any(x & label(0, i, b) and x & label(1, i, b)
                               for b in (0, 1)) for i in range(w))
        return not any(x & (1 << (4*w+i)) and x & label(i//w, i % w, 0)
                       for i in range(2*w))

    counts = profile(src, root, keep)
    assert counts[L] == counts[R] == (comb(w, k), w, 0)
    assert all(c <= w and m == int(v == V) for v, (_, c, m) in counts.items())
    assert decide(src, counts, w)[0] == 1 and decide(src, counts, w-1) is None
    print('logical width', w, 'child primes', counts[L][:2],
          'misses', sum(t[2] for t in counts.values()))

    # A balanced logical choice exists iff each position is occupied and
    # at least k positions permit each of the two values.
    sets = subsets(w, k)
    for y in range(1 << (2*w)):
        allowed = [s for s in sets if all(y & label(0, i, (s >> i) & 1)
                                           for i in range(w))]
        both = all(sum(bool(y & label(0, i, b)) for i in range(w)) >= k
                   for b in (0, 1))
        occupied = all((y >> (2*i)) & 3 for i in range(w))
        assert bool(allowed) == (both and occupied)
    for a, b in product(sets, repeat=2):
        assert (a != b) == ((a | b).bit_count() >= k+1)
        for small in range(1 << w):
            if small & ~(a | b) or small.bit_count() > k:
                continue
            assert any(not small & ~d for d in sets)


def pool(h):
    """In a switched position a mask must avoid W while hitting every h-set."""
    full = (1 << (2*h))-1
    words, large = subsets(2*h, h-1), subsets(2*h, h)
    assert all((u | v).bit_count() >= h for u, v in product(words, repeat=2)
               if u != v)
    resolved = {}
    for mask in range(full+1):
        if not all(mask & proof for proof in large):
            continue
        missed = [u for u in words if not u & mask]
        assert len(missed) <= 1
        if missed:
            assert mask == full ^ missed[0]
            resolved[mask] = missed[0]
    assert set(resolved.values()) == set(words)
    print('pool threshold', h, 'masks', full+1, 'exclusive masks', len(resolved))


if __name__ == '__main__':
    for width in (4, 6, 8):
        logical(width)
    for threshold in range(2, 7):
        pool(threshold)
