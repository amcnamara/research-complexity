"""Exact finite replay of the two-level support argument in pairs.md."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

from check import bits, examples, extend, subsets


def check(m, columns):
    left = (1 << m) - 1
    right = left << m
    full = left | right
    d = len(extend({}, columns))
    # Cyclic matchings partition all possible pairs. Each edge is a bit mask.
    matchings = [
        [(1 << i) | (1 << (m + (i + shift) % m)) for i in range(m)]
        for shift in range(m)
    ]
    edges = {e for matching in matchings for e in matching}
    assert len(edges) == m * m

    @lru_cache(None)
    def success(a):
        bad = (columns[x] for x in subsets(full) if (x & a).bit_count() in (1, 2))
        hit = extend({}, bad)
        return {b for b in subsets(full ^ a) if len(extend(hit, [columns[b]])) > len(hit)}

    def forbidden(t, mask, reveal, good):
        candidates = [c for c in good if not c & ~t and c & ~mask == reveal]
        if not candidates:
            return set()
        return {e for e in edges if e & mask == e and all(c & e != e for c in candidates)}

    @lru_cache(None)
    def spaces(t, edge):
        return [columns[x | edge] for x in subsets(t)]

    def first(t, al):
        cur = {}
        zeros = {}
        budget = 0
        chord = Q(1)
        for i in bits(left & ~t):
            new = extend(cur, (v for j in bits(right & ~t) for v in spaces(t, i | j)))
            a = min(m, len(new) - len(cur))
            # Rational chords majorize 2^(+a/m) and 2^(-a/m) respectively.
            if al & i:
                chord *= 1 - Q(a, 2*m)
                budget += a
                cur = new
            else:
                chord *= 1 + Q(a, m)
                zeros[i] = a
        assert budget <= len(cur) <= d
        return cur, zeros, chord

    def second(t, ar, start, zeros):
        failures = set()
        ratios = {}
        for i, cap in zeros.items():
            if cap == m:
                failures.update(i | j for j in bits(right & ~t))
                ratios[i] = Q(1)
                continue
            cur = start
            passed = failed = 0
            for j in bits(right & ~t):
                new = extend(cur, spaces(t, i | j))
                if len(new) > len(cur):
                    if ar & j:
                        cur = new
                        passed += 1
                    else:
                        failures.add(i | j)
                        failed += 1
            assert passed <= cap
            ratios[i] = Q(2**failed, 2**passed)
        return failures, ratios

    count = predictions = misses = charges = successes = total = 0
    for t in subsets(full):
        l = left & ~t
        r = right & ~t
        first_mean = Q(0)
        for al in subsets(l):
            start, zeros, chord = first(t, al)
            first_mean += chord * 2**al.bit_count()
            second_mean = defaultdict(Q)
            for ar in subsets(r):
                a = al | ar
                good = success(a)
                failures, ratios = second(t, ar, start, zeros)
                for i in zeros:
                    second_mean[i] += ratios[i] * 2**ar.bit_count()

                # Each visible class of B has the same conditional forbidden pairs.
                @lru_cache(None)
                def charged(mask, reveal):
                    z = forbidden(t, mask, reveal, good)
                    largest = max(sum(e in z for e in matching) for matching in matchings)
                    assert largest * m >= len(z)
                    success_mass = sum(2**x.bit_count() for x in subsets(mask)
                                       if (reveal | x) in good)
                    assert Q(success_mass, 3**mask.bit_count()) <= Q(5, 9)**largest
                    return z

                for b, mask in product(subsets(t), repeat=2):
                    count += 1
                    w = 1 << ((full ^ t).bit_count() + a.bit_count() + b.bit_count())
                    total += w
                    c = b | mask
                    marked = {e for e in edges if not e & (a | c)
                              and any((x | e) in good for x in subsets(c))}
                    fp = {e for e in marked if not e & t}
                    lost = {e for e in edges - marked if e & (t ^ c) == e}
                    assert fp <= failures
                    errors = fp | lost
                    predictions += w * sum(Q(1, 2**sum(e in errors for e in matching))
                                           for matching in matchings)
                    z = charged(mask, b & ~mask)
                    if b in good:
                        successes += w
                        for e in lost:
                            assert e in charged(mask | e, b & ~(mask | e))
                        misses += w * len(lost)
                        charges += w * len(z)
            assert all(second_mean[i] == 3**r.bit_count() for i in zeros)
        assert first_mean == 3**l.bit_count()
    assert count == 6**(2*m)
    assert total == 12**(2*m)
    assert predictions / (m * total) <= Q(287, 288)**m
    assert misses <= charges
    p = Q(successes, total)
    assert p == Q(sum(len(success(a)) for a in subsets(full)), 3**(2*m))
    # Exact test of (1) after clearing denominators and exponentiating.
    assert p**(1440*m) * 2**(m*m) <= 2**(288*d)
    return count, d, p, misses, charges


def main():
    assert 288**288 > 2 * 287**288 and 9**2 > 2 * 5**2
    count = positive_misses = 0
    for m in (1, 2, 3):
        for name, columns in examples(2*m):
            n, d, p, misses, charges = check(m, columns)
            count += n
            positive_misses += int(misses > 0)
            if name == "constant":
                assert p == Q(2, 3)**(2*m)
            if m == 3:
                print(name, "dimension", d, "covered", p, "miss and charge masses",
                      misses, charges)
    assert positive_misses > 0
    print("Weighted outcomes checked", count, "cases with misses", positive_misses)


if __name__ == "__main__":
    main()
