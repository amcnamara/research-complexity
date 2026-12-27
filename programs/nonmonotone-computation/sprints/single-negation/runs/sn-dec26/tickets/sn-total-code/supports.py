"""Check the grouped-support inclusions used in (20) on small label sets."""

from itertools import product

from checks import closure, dual, table, tables, value, words


def partitions(m, seq=(), k=0):
    # Zero is retained. Other identifiers number the distinct functions.
    if len(seq) == m:
        yield tuple(sum(1 << i for i, j in enumerate(seq) if j == a) for a in range(k+1))
    else:
        for a in range(k+2):
            yield from partitions(m, seq+(a,), max(k, a))


def available(data):
    retained, *classes = data
    whole = sum(data)
    vectors = [sum(c for i, c in enumerate(classes) if z >> i & 1)
               for z in words(len(classes))]
    for r in words(whole.bit_length()):
        if r & ~retained:
            continue
        for z in vectors:
            yield r, z, classes, vectors


def test():
    pairs = points = memberships = skips = repeated = 0
    for m in range(1, 4):
        all_bits = (1 << m)-1
        splits = [item for data in partitions(m) for item in available(data)]
        for a, u, v in product(range(m), tables(m), tables(m)):
            b = m-1-a
            left = closure(m, u, a)
            top = dual(m, closure(m, v, b))
            if left & ~top:
                continue
            pairs += 1
            low = table(m, lambda z: z.bit_count() <= a)
            h = dual(m, v) | (low & u)
            for r, z, groups, vectors in splits:
                x = r | z
                yes = value(h, x)
                w = x if yes else all_bits ^ x
                test_gate, limit = (u, a) if yes else (v, b)
                d = w & sum(groups)
                selections = set()
                largest = -1
                for s in words(m):
                    if s & ~w or s.bit_count() > limit or not value(test_gate, s):
                        continue
                    touched = sum(group for group in groups if group & s)
                    assert not touched & ~d
                    omitted = sum(bool(group & d) and not group & s for group in groups)
                    largest = max(largest, omitted)
                    for p in vectors:
                        if touched & ~p or p & ~d:
                            continue
                        masked = r | (p if yes else sum(groups) ^ p)
                        assert not (masked & ~x if yes else x & ~masked)
                        assert value(h, masked) == yes
                        selections.add(p)
                if not selections:  # Coverage is required only on codewords.
                    continue
                assert d in selections and len(selections) >= 2**largest
                points += 1
                skips += largest > 0
                repeated += any(q.bit_count() > 1 for q in groups)
                memberships += len(selections)
    print("support pairs", pairs, "covered grouped words", points,
          "repetitions", repeated, "omissions", skips, "pattern memberships", memberships)


if __name__ == "__main__":
    test()
