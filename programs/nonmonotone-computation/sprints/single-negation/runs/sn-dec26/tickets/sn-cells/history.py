"""Exhaustive two-input stages and positive substitution in history.md."""

from itertools import product


def below(x, y):
    return x & ~y == 0


def tables(n):
    return list(product((0, 1), repeat=2**n))


def comparisons(n):
    return [(x, y) for x, y in product(range(2**n), repeat=2) if below(x, y)]


def increasing(n):
    order = comparisons(n)
    return [t for t in tables(n) if all(t[x] <= t[y] for x, y in order)]


def stages():
    positive = increasing(3)
    order = comparisons(2)
    accepted = strict = total = only_low = only_high = cases = 0
    for prior, test, a, b in product(increasing(2), tables(2), positive, positive):
        stage = [((a, b)[test[y]][2*y], (a, b)[test[y]][2*y+1]) for y in range(4)]
        result = [stage[y][prior[y]] for y in range(4)]
        monotone = all(result[y] <= result[z] for y, z in order)
        low = all(result[y] <= stage[z][prior[y]] for y, z in order)
        high = all(stage[y][prior[z]] <= result[z] for y, z in order)
        assert not (low or high) or monotone
        total += monotone
        cases += 1
        only_high += high and not low
        only_low += low and not high
        if low and high:
            accepted += 1
            strict += any(stage[y][v] > stage[z][v] for y, z in order for v in set(prior))
            for l, r in order:
                # Every intermediate trial at every in-between history
                # gives the two bounds by positivity in history.
                for y in range(4):
                    if below(l, y) and below(y, r):
                        for v in range(prior[l], prior[r]+1):
                            assert result[l] <= stage[y][v] <= result[r]
    assert strict and only_low and only_high
    print("stages", cases, "increasing answers", total, "both comparisons", accepted,
          "strict", strict, "only lower", only_low, "only upper", only_high)


def merges():
    order = comparisons(2)
    one_bit = increasing(1)
    count = 0
    for prior, answer in product(increasing(2), repeat=2):
        def bounds(l, r, w):
            return all((not below(y, l) or answer[y] <= w[prior[y]]) and
                       (not below(r, y) or w[prior[y]] <= answer[y])
                       for y in range(4))

        for (l, r), (p, q), u, v in product(order, order, one_bit, one_bit):
            if not (below(r, q) and bounds(l, r, u) and bounds(p, q, v)):
                continue
            w = tuple(x | y for x, y in zip(u, v))
            assert bounds(p, q, w)
            for j in range(prior[p], prior[q]+1):
                assert answer[p] <= w[j] <= answer[q]
            count += 1
    print("admissible merges", count)


def exceptions():
    # Allow an arbitrary two-bit history. At each raw word, only
    # monotonicity in the history is imposed before testing (24).
    order = comparisons(2)
    intervals = [(y, z, [w for w in range(4) if below(y, w) and below(w, z)])
                 for y, z in order]
    positive = increasing(2)
    histories = [tuple(2*a+b for a, b in zip(u, v))
                 for u, v in product(positive, repeat=2)]
    settings = {bits: [a for a in range(4) if a & bits == a] for bits in range(4)}
    checks = accepted = 0
    for prior, stage in product(histories, product(positive, repeat=4)):
        out = [stage[y][prior[y]] for y in range(4)]
        if any(out[y] > stage[z][prior[y]] or stage[y][prior[z]] > out[z]
               for y, z in order):
            continue
        accepted += 1
        for y, z, trials in intervals:
            for bits, choices in settings.items():
                for a in choices:
                    for w in trials:
                        if a == prior[y] & bits:
                            assert out[y] <= stage[w][(prior[y] & ~bits) | a]
                        if below(a, prior[z] & bits):
                            assert stage[w][(prior[z] & ~bits) | a] <= out[z]
                        checks += 1
    print("admissible history maps", accepted, "setting/trial checks", checks)


def mix_ports():
    count = strict = clip = 0
    for out in increasing(3):
        for low, m, high in product(range(8), repeat=3):
            if not (below(low, m) and below(m, high)):
                continue
            for a, b in ((0, 0), (0, 1), (1, 1)):
                for g in (0, 1):
                    answer = a or (b and not g)
                    if out[high if g else low] != answer:
                        continue
                    assert (a or (b and out[m])) == answer
                    count += 1
                    strict += low != m and m != high
                    clip += out[m] != answer
    assert strict and clip
    print("port mixtures", count, "strictly intermediate", strict, "needed clipping", clip)


if __name__ == "__main__":
    stages()
    merges()
    exceptions()
    mix_ports()
