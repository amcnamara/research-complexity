"""Finite adverse controls for l2-check-cap. No imports from l2-direct."""
from functools import cache
from itertools import combinations, product


def clog(x):
    assert x > 0
    return (x - 1).bit_length()


def counts():
    # The whole q power is used. Include v just above and below powers of two.
    q = 1 << 32784
    cases = 0
    for delta in (3, 4, 17, 1025):
        L, J = delta + 1, 1000 * delta
        scale = 10 * (4 * L + 2) * q**3
        for shift in (0, 1, 9, 31):
            base = 1 << (clog(scale) + shift)
            for dv in (-1, 0, 1, 2, 3, 4):
                v = base + dv
                n = v // scale
                for m in {0, n // 2, min(n - 1, delta) * n // 2}:
                    T = 2*m*q**3 + (L*n - 2*m)*q**2
                    Z = (delta*n - 2*m)*q**2
                    trees = (L*n + m)*q
                    N = 4*T - Z - 2*trees
                    R = N + Z + 2*n
                    assert 2*R <= 3*N and 2*trees + 4*n <= T
                    e = next(i for i in range(5) if (v - N - R - 8*i) % 5 == 0)
                    z = (v - N - R - 8*e)//5
                    r = R + 6*e + 4*z
                    k = r//(J+1)
                    assert z >= 0 and r % 2 == 0 and N + 2*e + z + r == v
                    a, c = m*q**3, delta*k//2
                    arbitrary = a + c + r - z + e
                    ordered = a + c + 2*n*(J+3) + 3*k + e
                    assert 80*a <= v and 2000*c <= v and 20000*n*(J+3) <= v
                    for C, width, saving in [(arbitrary, 5, 6), (ordered, 4, 11)]:
                        blocks = (2*C + width)//width
                        assert clog(blocks) + saving <= clog(16*v)
                    cases += 1
    print("large alphabet floor and ceiling cases", cases)


def matches(widths, labels):
    if not widths:
        yield ()
        return
    for block in combinations(labels, widths[0]):
        rest = tuple(i for i in labels if i not in block)
        for tail in matches(widths[1:], rest):
            yield (block,) + tail


def lex_test():
    count = vectors = 0
    for widths in product(range(1, 5), repeat=4):
        size = sum(widths)
        if size > 9:
            continue
        labels = tuple(range(10, 10 + size))
        prefix = tuple(tuple(range(4 - d)) for d in widths)
        rows = [tuple(p + b for p, b in zip(prefix, blocks))
                for blocks in matches(widths, labels)]
        best = min(rows)
        assert tuple(i for row in best for i in row if i >= 10) == labels
        assert rows.count(best) == 1
        count += len(rows)
        vectors += 1
    # Consecutive request labels in a *different* guest-block order.
    tags = (0, 1, 0, 1)
    best = min(matches((1, 1, 1, 1), (10, 11, 12, 13)))
    by_partner = [tag for _, tag in sorted(zip(best, tags))]
    assert by_partner == [0, 1, 0, 1] and by_partner != sorted(tags)
    print("degree vectors and sorted matching lists", vectors, count)


def points(mask):
    return [j for j in range(mask.bit_length()) if mask >> j & 1]


@cache
def hull(mask):
    # Odd sums, constructed by closure under ternary addition.
    a = set(points(mask))
    while True:
        b = {x ^ y ^ z for x in a for y in a for z in a}
        if b == a:
            return sum(1 << x for x in a)
        a = b


def dimension(mask):
    return max(0, hull(mask).bit_count().bit_length() - 1)


def slices(d):
    for normal in range(1, 1 << d):
        for side in (0, 1):
            yield sum(1 << x for x in range(1 << d)
                      if (normal & x).bit_count() % 2 == side)


def drop_test():
    tests = empty = multiple = 0
    for d in range(1, 4):
        for mask in range(1, 1 << (1 << d)):
            for H in slices(d):
                sub = mask & H
                if mask == sub:
                    continue
                if sub:
                    diff = dimension(mask) - dimension(sub)
                    assert diff >= 1
                    multiple += diff > 1
                else:
                    empty += 1
                tests += 1
    assert empty and multiple
    print("strict restrictions, empty, nonempty multilevel", tests, empty, multiple)


def circuit(ports, width):
    # One bit of a Python integer per input word. Compile the selector
    # and recursive guards using binary operations. Complement only the
    # one aggregate bit per depth. Other uses of bitwise operations on
    # indices describe fixed wiring or compute the reference answer.
    sizes = [1 << len(group) for group in ports]
    offsets = [sum(sizes[:i]) for i in range(len(ports))]
    full = tuple((1 << k) - 1 for k in sizes)
    num_words = 1 << sum(sizes)
    high = (1 << num_words) - 1
    variables = [sum(1 << x for x in range(num_words) if x >> i & 1)
                 for i in range(sum(sizes))]
    D = sum(map(len, ports))
    B = (D + width)//width
    physical_nots = 0
    binary = 0

    def both(x, y):
        nonlocal binary
        binary += 1
        return x & y

    def either(x, y):
        nonlocal binary
        binary += 1
        return x | y

    def combine(fn, seq, initial):
        for x in seq:
            initial = fn(initial, x)
        return initial

    def conjunction(xs):
        return combine(both, xs, high)

    def disjunction(xs):
        return combine(either, xs, 0)

    @cache
    def exists(i, mask):
        return disjunction(variables[offsets[i] + x] for x in points(mask))

    @cache
    def rank_bits(i, mask):
        # Dimension >= k is witnessed by k+1 affinely independent points.
        return [disjunction(conjunction(variables[offsets[i] + x] for x in S)
                            for S in combinations(points(mask), k + 1)
                            if dimension(sum(1 << x for x in S)) == k)
                for k in range(1, len(ports[i])+1)]

    @cache
    def table(domain):
        t = [high] + [0]*D
        for i, mask in enumerate(domain):
            for b in rank_bits(i, mask):
                t = [high] + [either(t[j], both(t[j-1], b)) for j in range(1, D+1)]
        return t

    def at(domain, index):
        return table(domain)[index] if index <= D else 0

    flags = [high]
    for step in range(clog(B), 0, -1):
        aggregate = disjunction(both(flag, at(full, width*((2*i + 1) << (step-1))))
                                for i, flag in enumerate(flags))
        flipped = aggregate ^ high
        physical_nots += 1
        flags = [both(flag, side) for flag in flags for side in (flipped, aggregate)]
        assert sum(flags) == high and disjunction(flags) == high
    assert not any(flags[B:]) and physical_nots == clog(B)

    def selected(domain, extra):
        return disjunction(both(flag, at(domain, k*width + extra))
                           for k, flag in enumerate(flags[:B]))

    projections = [tuple(sum(((x >> e) & 1) << j for j, e in enumerate(group))
                         for group in ports) for x in range(1 << (D//2))]
    tests = [(i, H) for i, group in enumerate(ports) for H in slices(len(group))]

    @cache
    def node(domain, w):
        ok = conjunction(exists(i, mask) for i, mask in enumerate(domain))
        guard = both(ok, selected(domain, 0))
        if w == 0:
            return guard
        bits, answers = [], []
        for i, H in tests:
            bits.append(exists(i, domain[i] & (full[i] ^ H)))
            child = domain[:i] + (domain[i] & H,) + domain[i+1:]
            answers.append(node(child, w - 1))
        # Finite truth-equivalent body. A missing sign kills every true
        # instance, and any pair of high signs forces a false positive.
        compatible = disjunction(conjunction(bit for bit, (i, H) in zip(bits, tests)
                                              if not H >> x[i] & 1) for x in projections)
        covered = conjunction(either(b, a) for b, a in zip(bits, answers))
        conflict = disjunction(both(b, a) for b, a in zip(bits, answers))
        body = either(conflict, both(compatible, covered))
        return both(guard, either(selected(domain, w), body))

    # Free one external incidence at a time from a coherent zero word.
    # All ranks and all block choices must occur, even on positives.
    chain = [1] * len(ports)
    for i, group in enumerate(ports):
        for j in range(len(group)):
            chain[i] |= chain[i] << (1 << j)
            word = sum(z << off for z, off in zip(chain, offsets))
            r = sum(len(before) for before in ports[:i]) + j + 1
            assert all(z & 1 for z in chain)
            assert sum(dimension(z) for z in chain) == r
            assert flags[r//width] >> word & 1
    got = node(full, width)
    for word in range(num_words):
        lists = [(word >> off) & mask for off, mask in zip(offsets, full)]
        r = sum(dimension(z) for z in lists)
        assert flags[r//width] >> word & 1
        expected = any(all(hull(z) >> p & 1 for z, p in zip(lists, x)) for x in projections)
        assert got >> word & 1 == expected
    return num_words, physical_nots, binary


def closures():
    # Two groups of two vertices. Three parallel internal edges per group,
    # two distinct edges between groups. Each original vertex has four ports.
    incident = [(0, 2, 3, 4), (1, 2, 3, 4), (0, 5, 6, 7), (1, 5, 6, 7)]

    @cache
    def combine(first, second):
        return sum(1 << b for b in range(4)
                   if any(first >> (2*k + b%2) & second >> (2*k + b//2) & 1
                          for k in range(8)))

    def compress(rows):
        return combine(*rows[:2]), combine(*rows[2:])

    def family(maxima, subsets):
        result = set()
        for a, b in maxima:
            result.update((x, y) for x in range(16) for y in range(16)
                          if ((x & a, y & b) == ((x, y) if subsets else (a, b))))
        return result

    images = set()
    for word in range(256):
        rows = [1 << sum(((word >> e) & 1) << j for j, e in enumerate(E))
                for E in incident]
        images.add(compress(rows))
    positives = family(images, False)
    assert all(hull(a) & hull(b) for a, b in positives)

    @cache
    def bob(tables, charge):
        return sum(1 << addr for addr in range(16)
                   if sum((t >> ((addr >> j) & 1)) & 1
                          for j, t in enumerate(tables)) % 2 == charge)

    shadows = set()
    for tables in product(range(4), repeat=8):
        sub = [tuple(tables[e] for e in E) for E in incident]
        for charge in range(4):
            rows = [bob(block, charge == j) for j, block in enumerate(sub)]
            shadows.add(compress(rows))
    negatives = family(shadows, True)
    assert not positives & negatives
    assert all(not hull(a) & hull(b) for a, b in negatives)
    print("compressed upward and downward pairs", len(positives), len(negatives))


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    counts()
    lex_test()
    drop_test()
    closures()
    for ports in [((0, 1), (0, 1)), ((0,), (0, 1), (1,), ()),
                  ((0, 1), (1, 2), (2, 0)), ((), ())]:
        trials = [circuit(ports, w) for w in range(1, 6)]
        print(ports, "words per width", trials[0][0],
              "NOTs", [t[1] for t in trials], "binary ops", [t[2] for t in trials])


if __name__ == "__main__":
    main()
