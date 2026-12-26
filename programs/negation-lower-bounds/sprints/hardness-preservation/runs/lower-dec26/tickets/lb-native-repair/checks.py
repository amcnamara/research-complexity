"""Small exhaustive controls. Run with Python 3, no dependencies."""
from itertools import product
from math import prod


def sub(a, b):
    return not a & ~b


def intervals():
    # Two owners, four labels each. Edges 0,1 carry labels 0,1 and
    # are marked. Edges 2..5 carry 0..3. The other owner can borrow
    # edge 0. Mixed-only implicants in the physical DNF can survive.
    pure = (1 | 4 | 16, 2 | 8 | 32)
    mixed = ((1 | 16, 1), (2 | 32, 1))
    traces = (1, 2)
    def accepts(x, s, other):
        v = (x << 2) | s
        return any(sub(t, v) for t in pure) or any(
            sub(t, v) and sub(loan, other) for t, loan in mixed)
    def physical(x, y, s, t):
        on = (s | x << 2) | (t | y << 2) << 6
        terms = list(pure) + [u << 6 for u in pure]
        for own, loan in mixed:
            terms += [own | (loan << 6), loan | (own << 6)]
        return any(sub(u, on) for u in terms)
    strict = cases = 0
    for x in range(16):
        for s in traces:
            low, high = accepts(x, s, 0), accepts(x, s, 3)
            strict += low < high
            for t in traces:
                assert low <= accepts(x, s, t) <= high
        for foreign in product(range(4), repeat=2):
            assert (sub(5, x) or sub(10, x)) == any(
                sub(s, x) and accepts(x, s, t) for s, t in zip(traces, foreign))
        for y, s, t in product(range(16), traces, traces):
            assert physical(x, y, s, t) == (accepts(x, s, t) or accepts(y, t, s))
            cases += 1
    assert strict
    print("intervals: joint cases", cases, "strict endpoint gaps", strict)


def walsh():
    for q in (4, 8):
        words = [sum(((i & j).bit_count() % 2) << j for j in range(q))
                 for i in range(q)]
        balls = [{x for x in range(1 << q) if (w ^ x).bit_count() < q // 4}
                 for w in words]
        union = set.union(*balls)
        count = 0
        for options in product((1, 2, 3), repeat=q):
            # Nonempty subset of {zero,one} per majority position.
            attainable = {sum(v << j for j, v in enumerate(z))
                          for z in product(*[[b for b in (0, 1) if o >> b & 1]
                                             for o in options])}
            defaults = True
            for w, ball in zip(words, balls):
                mismatches = sum((o >> (1 - (w >> j & 1))) & 1
                                 for j, o in enumerate(options))
                matches = sum((o >> (w >> j & 1)) & 1 for j, o in enumerate(options))
                assert (q - matches < q // 4) == bool(ball & attainable)
                defaults &= mismatches >= q // 4
            assert defaults == bool(attainable - union)
            count += 1
        assert count == prod([3] * q)
        print("Walsh length", q, "majority subcubes", count)


def rows():
    words = (0b000111, 0b111000)
    limit = 4
    counts = [0, 0, 0]
    for p in range(64):
        for r in range(64):
            if p & r:
                continue
            for m, i in product(words, range(6)):
                j = 1 << i
                k = m & ~j & r
                if not m & j or not sub(m & ~j, p | k):
                    continue
                tests = (j & r, not j & p, not j & (p | r))
                for case, ok in enumerate(tests):
                    if not ok:
                        continue
                    x = k if case == 1 else k | j
                    primary = p | (x & r)
                    if primary.bit_count() >= limit:
                        continue
                    assert [n for n in words if (n & ~primary).bit_count() <= 1] == [m]
                    y = (False, True, bool(x & j))[case]
                    def win(helper):
                        return ((sub(m, primary) and y)
                                or (sub(m, primary) and helper)
                                or (sub(m & ~j, primary) and y and helper))
                    assert not win(False) and win(True)
                    counts[case] += 1
    assert min(counts)
    # Outside the premise: two words collide after one deletion.
    m, n, primary = 0b111, 0b1011, 0b11
    assert m != n and all((w & ~primary).bit_count() == 1 for w in (m, n))
    print("zero, bypass, split rows", counts, "and overlap control")


if __name__ == "__main__":
    intervals()
    walsh()
    rows()
