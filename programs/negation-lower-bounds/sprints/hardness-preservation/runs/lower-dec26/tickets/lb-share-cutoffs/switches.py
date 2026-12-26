"""Finite checks for the cyclic replacements and the prefix repair primitive."""

from itertools import product
from collections import Counter
from math import comb


def orbit(word, n):
    mask = (1 << n) - 1
    return {((word << i) | (word >> (n - i))) & mask for i in range(n)}


def pins(table, n):
    return Counter((w.bit_count(), i, (w >> i) & 1)
                   for w, answer in enumerate(table) if answer for i in range(n))


def test():
    n = 7
    weights = range(n + 1)
    cube = range(1 << n)
    patterns = orbit(7, n)
    original = [any((w & p) == p for p in patterns) for w in cube]
    reps = [min(orbit(w, n)) for w in cube]
    cuts = {}
    for k in weights:
        eligible = sorted(set(reps[w] for w in cube if w.bit_count() == k))
        count = sum(original[w] for w in cube if w.bit_count() == k)
        if 0 < k < n:
            assert count % n == 0
            count //= n
        cuts[k] = set(eligible[:count])
        assert len(cuts[k]) == count
    # At weight 3 use the least rotation. At weight 4 move the orbit
    # containing 1111 out of the chosen set.
    assert reps[7] in cuts[3]
    assert reps[15] in cuts[4]
    free = {reps[w] for w in cube if w.bit_count() == 4} - cuts[4]
    cuts[4].remove(reps[15])
    cuts[4].add(min(free))
    value = [reps[w] in cuts[w.bit_count()] for w in cube]
    assert pins(value, n) == pins(original, n)
    assert value[7] and not value[15]
    arc = {}
    for i, sign in product(range(n), (1, -1)):
        arc[i, sign] = next(w for w in cube if not (w >> i) & 1
                            and value[w | (1 << i)] - value[w] == sign)
    checked = 0
    for i, j in product(range(n), repeat=2):
        u, v = arc[i, 1], arc[j, -1]
        before = (u | (1 << i)) | (v << n)
        after = u | ((v | (1 << j)) << n)
        assert before.bit_count() == after.bit_count()
        assert (before ^ after) == (1 << i) | (1 << (n + j))
        mask = (1 << n) - 1
        assert value[before & mask] and value[before >> n]
        assert not value[after & mask] and not value[after >> n]
        checked += 1
    # A binary cutoff hardwires any integer quota among the completions.
    quotas = 0
    for k in weights:
        choices = [w for w in cube if w.bit_count() == k]
        for j in range(comb(n, k) + 1):
            bound = choices[j] if j < len(choices) else (1 << n)
            assert sum(w < bound for w in choices) == j
            quotas += 1
    # On a prescribed total weight every literal has a positive implementation.
    for w in cube:
        for i in range(n):
            assert ((w & ~(1 << i)).bit_count() >= w.bit_count()) == (not (w >> i) & 1)
    print(f"changed words={sum(a != b for a,b in zip(original,value))}, "
          f"cross-branch swaps={checked}, quotas={quotas}, dual literals={n*len(cube)}")


if __name__ == "__main__":
    test()
