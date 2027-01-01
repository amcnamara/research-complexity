"""Integral checks on the non-correlation controls in tuples.md."""

from collections import Counter
from itertools import combinations, product
from math import prod


def block(p, q):
    # Positions 0 through p-1 are the anchors.
    table = {}
    balanced = readings = words = 0
    for tags in product(range(p), repeat=q):
        groups = tuple(range(p)) + tags
        counts = Counter(tags)
        even = max(counts[i] for i in range(p)) - min(counts[i] for i in range(p)) <= 1
        balanced += even
        ties = tuple(sum(1 << j for j, a in enumerate(groups) if a < l)
                     for l in range(p + 1))
        sizes = tuple(x.bit_count() for x in ties)
        prices = tuple(sizes[i] + sizes[i+1] for i in groups)
        for mask in range(1 << (p + q)):
            cost = sum(c for j, c in enumerate(prices) if (mask >> j) & 1)
            loss = cost - mask.bit_count()**2
            assert loss >= 0 and (loss == 0) == (mask in ties)
            words += 1
        for a in range(p):
            eligible = tuple(x for x in ties
                             if (a == 0 or (x >> (a-1)) & 1)
                             and (a == p-1 or not ((x >> (a+1)) & 1)))
            assert eligible == ties[a:a+2]
        # Including the apex can only increase the information.
        for s in range(p + 2):
            for indices in combinations(range(p + 1), s):
                patterns = [tuple((ties[l] >> j) & 1 for l in indices)
                            for j in range(p + q)]
                classes = Counter(patterns[:p])
                assert len(classes) <= s + 1
                assert (len(classes) == p) == all(i in indices for i in range(1, p))
                for j, a in enumerate(tags):
                    assert patterns[p+j] == patterns[a]
                if even:
                    ambiguity = prod(classes[pat] for pat in patterns[p:])
                    assert p**q <= ambiguity * (s + 1)**(p + q)
                readings += 1
        assert ties not in table
        table[ties] = tags
    assert len(table) == p**q <= balanced * (q + 1)**p
    return table, words, readings, balanced


def main():
    words = readings = balanced = arrays = 0
    tables = {}
    for p in range(2, 6):
        for q in range(1, 5):
            table, n, k, b = block(p, q)
            tables[p, q] = table
            words += n
            readings += k
            arrays += len(table)
            balanced += b
    # Two chains, no identifications, and two free bits.
    traces = {frozenset(product(left, right, range(4)))
              for left, right in product(tables[2, 3], tables[3, 2])}
    assert len(traces) == 2**3 * 3**2
    assert all(len(t) == 3 * 4 * 4 for t in traces)
    print(f"{arrays} arrays ({balanced} balanced), {words} bit tests, "
          f"{readings} sets of lengths, {len(traces)} product traces")


if __name__ == "__main__":
    main()
