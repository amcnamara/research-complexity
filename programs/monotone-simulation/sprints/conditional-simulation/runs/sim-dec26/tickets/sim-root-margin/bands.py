"""Small exhaustive checks of (2), including inconsistent sign behavior."""

from functools import cache
from itertools import combinations


def monotone_functions(m):
    for table in range(1 << (1 << m)):
        if all(
            not ((table >> x) & 1) or (table >> (x | 1 << i)) & 1
            for x in range(1 << m)
            for i in range(m)
        ):
            yield tuple(bool((table >> x) & 1) for x in range(1 << m))


def dictionaries(m):
    # Include insufficient dictionaries on purpose. Every witness S is
    # separated by one containing its complement as a mask.
    full = (1 << m) - 1
    yield ()
    yield tuple(1 << i for i in range(m))
    for w in range(1 << m):
        yield (w, full ^ w, w | 1, w ^ (full >> 1))


def check(m, f, k, d, x):
    full = (1 << m) - 1
    words = range(1 << m)
    weight = x.bit_count()
    combined = [False] * (m + 1)
    calls = 0
    nonzero = 0
    for masks in dictionaries(m):
        covered = [
            word
            for word in words
            if f[word] and word.bit_count() <= k
            and all(any(u & bit and not u & word for u in masks)
                    for bit in bits(full ^ word))
        ]

        @cache
        def node(indices, p):
            nonlocal calls, nonzero
            calls += 1
            w = 0
            for j in bits(indices):
                w |= masks[j.bit_length() - 1]
            z = x & ~w
            r = d - indices.bit_count()
            assert r >= 0 and 0 <= p <= m

            def literal(bit):
                nonlocal nonzero
                if not r:
                    return (z & ~bit).bit_count() >= p
                result = False
                for j, u in enumerate(masks):
                    if indices & (1 << j) or not bit & u:
                        continue
                    count = (z & u & ~bit).bit_count()
                    for t in range(min(p, count) + 1):
                        child = node(indices | (1 << j), p - t)
                        nonzero += int(t > 0 and child[side])
                        result |= child[side]
                return result

            outputs = []
            for side in (0, 1):
                neg = w | sum(bit for bit in bits(full ^ w) if literal(bit))
                guard = z.bit_count() >= p
                # Two positive extensions of the same function on exact signs.
                low = f[z] and (z | neg) == full
                high = f[z] or bool(z & neg)
                outputs.append(guard and (low, high)[side])
            assert not outputs[0] or outputs[1]
            if z.bit_count() == p and any((s & z) == s for s in covered):
                assert outputs[0], (m, f, d, x, masks, indices, p, "miss")
            if z.bit_count() <= p + r and not f[z]:
                assert not outputs[1], (m, f, d, x, masks, indices, p, "false yes")
            return tuple(outputs)

        # Include off-path states and both empty and overlapping masks.
        for h in range(min(d, len(masks)) + 1):
            for chosen in combinations(range(len(masks)), h):
                for p in range(m + 1):
                    node(sum(1 << j for j in chosen), p)
        for a in range(m + 1):
            answers = [node(0, p) for p in range(a, min(a + d, m) + 1)]
            combined[a] |= any(pair[0] for pair in answers)
            if a <= weight <= a + d and not f[x]:
                assert not any(pair[1] for pair in answers)
        node.cache_clear()
    for a, answer in enumerate(combined):
        assert (weight >= a and (answer or weight > a + d)) == (
            weight > a + d or (weight >= a and f[x])
        )
    return calls, nonzero


def bits(word):
    while word:
        yield word & -word
        word &= word - 1


def main():
    total = tests = states = counts = 0
    for m in range(1, 5):
        for f in monotone_functions(m):
            total += 1
            k = max([1] + [
                x.bit_count() for x in range(1 << m)
                if f[x] and all(not f[x ^ bit] for bit in bits(x))
            ])
            for d in range(4):
                for x in range(1 << m):
                    tests += 1
                    calls, nonzero = check(m, f, k, d, x)
                    states += calls
                    counts += nonzero
    assert total == 3 + 6 + 20 + 168 and counts
    print(f"{total} monotone functions, {tests} input/depth cases, "
          f"{states} states, {counts} successful positive-count terms")


if __name__ == "__main__":
    main()
