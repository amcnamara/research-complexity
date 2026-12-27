"""Exhaustive support tests. A word or a support is a mask of raw labels."""
from itertools import combinations
from math import comb


def features(n, k):
    return [sum(1 << i for i in js)
            for j in range(min(k, n) + 1)
            for js in combinations(range(n), j)]


def vector(terms, s):
    return sum(1 << j for j, t in enumerate(terms) if not (t & ~s))


def select(rows, vectors):
    """Gaussian elimination over F_2. Keep originals, never the reduced rows."""
    pivots = {}
    chosen = []
    for s in rows:
        v = vectors[s]
        while v:
            col = v.bit_length() - 1
            if col not in pivots:
                pivots[col] = v
                chosen.append(s)
                break
            v ^= pivots[col]
    return chosen


def all_families():
    terms = features(4, 2)
    v = {s: vector(terms, s) for s in range(16)}
    # Pack all 16 inputs as the bit positions of an integer.
    ok = [sum(1 << x for x in range(16) if (s & ~x).bit_count() <= 2)
          for s in range(16)]
    hit = [sum(1 << x for x in range(16) if not (s & ~x)) for s in range(16)]
    witness = [sum(1 << x for x in range(16)
                   if (v[s] & v[15 ^ x]).bit_count() % 2) for s in range(16)]
    assert all((hit[s] ^ witness[s]) & ok[s] == 0 for s in range(16))
    valid = compressed = changed = 0
    for mask in range(1 << 16):
        rows = [s for s in reversed(range(16)) if mask >> s & 1]
        chosen = select(rows, v)
        assert len(chosen) <= len(terms)
        legal, target, result = 65535, 0, 0
        for s in rows:
            legal &= ok[s]
            target |= hit[s]
        for s in chosen:
            result |= hit[s]
        assert not result & ~target
        assert not (result ^ target) & legal
        valid += legal.bit_count()
        compressed += len(rows) > len(chosen)
        changed += (result ^ target).bit_count()
    print("families", 1 << 16, "promised words", valid,
          "shortened lists", compressed, "lost off promise", changed)


def controls():
    # The all-subsets family has no missing-label guarantee at x=0.
    # With three labels the constant support is dropped in this order.
    v = {s: vector(features(3, 2), s) for s in range(8)}
    assert select(reversed(range(8)), v) == list(range(7, 0, -1))
    # Every k-set is the sole witness on its own k-layer word.
    for n in range(1, 11):
        for k in range(min(n, 4) + 1):
            terms = features(n, k)
            rows = [t for t in terms if t.bit_count() == k]
            vs = {s: vector(terms, s) for s in rows}
            assert len(select(rows, vs)) == comb(n, k)
            assert all([s for s in rows if not s & ~x] == [x] for x in rows)
    # Opposite outcomes with equal aggregate missing counts. Moreover
    # the sum of the two positive words equals that of the two negatives.
    family = [3, 12]
    for x in range(16):
        sizes = [(s & ~x).bit_count() for s in family]
        if max(sizes) <= 1:
            assert (sum(sizes) < len(family)) == (0 in sizes)
        if x in (3, 12, 5, 10):
            assert sum(sizes) == 2 and ((0 in sizes) == (x in (3, 12)))
    print("controls passed")


if __name__ == "__main__":
    controls()
    all_families()
