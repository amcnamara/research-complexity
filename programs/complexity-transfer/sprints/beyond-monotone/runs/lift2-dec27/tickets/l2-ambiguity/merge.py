"""Finite checks for the asymmetric comparison and a local switch test."""

from random import Random


def shifted(flags, lookup, n):
    """Positive selection from a padded array with negative indices."""
    assert sum(flags) == 1
    length = (len(flags) - 1).bit_length()
    arr = {i: lookup(i) for i in range(1 - n, 1 << length)}
    for j in range(length):
        one = any(f for a, f in enumerate(flags) if a & (1 << j))
        zero = any(f for a, f in enumerate(flags) if not a & (1 << j))
        arr = {i: (zero and old) or (one and arr.get(i + (1 << j), 0))
               for i, old in arr.items()}
    return [arr[-i] for i in range(n)]


def traverse(table, q, flags):
    """One shared producer per cut on this input, arbitrary serial dependence."""
    k = len(table)
    x = shifted(flags, lambda i: q >= i, 1 << k)
    prefix = [True]
    supplied = 0
    steps = []
    for j, producer in enumerate(table):
        c = (producer >> supplied) & 1
        b = any(f and x[((2*z + 1) << (k-1-j)) - 1]
                for z, f in enumerate(prefix))
        supplied = 2*supplied + b
        steps.append((c, b))
        prefix = [f and signal for f in prefix for signal in (b, c)]
    fold = True
    for c, b in reversed(steps):
        fold = (c and b) or ((c or b) and fold)
    return x[0] or (x[-1] and fold), prefix, supplied


def trial(table, m, q, all_queries):
    k = len(table)
    n = 1 << k
    count = n + m - 1
    ref = 0
    for producer in table:
        ref = 2*ref + (1 - ((producer >> ref) & 1))
    p = n-1-ref
    if all_queries:
        for a in range(count):
            ge, _, _ = traverse(table, q, [i == a for i in range(count)])
            assert ge == (p + q >= a)
    active = {(0, count): True}
    for _ in range((count-1).bit_length()):
        flags = [False]*count
        for (lo, hi), f in active.items():
            flags[(lo+hi)//2] |= f
        ge, _, _ = traverse(table, q, flags)
        nxt = {}
        for (lo, hi), f in active.items():
            mid = (lo+hi)//2
            if mid == lo:
                nxt[lo, hi] = f
            else:
                nxt[lo, mid] = f and not ge
                nxt[mid, hi] = f and ge
        active = nxt
    flags = [active[i, i+1] for i in range(count)]
    assert flags == [i == p+q for i in range(count)]
    ge, prefix, supplied = traverse(table, q, flags)
    assert ge and supplied == ref and prefix == [z == p for z in range(n)]
    # Check each possible selected index by its coordinate vector.
    for j in range(m) if all_queries else [q, (q+1) % m]:
        selected = shifted(flags, lambda i: i == j, n)
        assert any(e and d for e, d in zip(prefix, selected)) == (j == q)
    return count if all_queries else 0


def switches():
    """All common address flips at a trivalent or a spare cycle site."""
    total = 0
    cycle, arm, request = 3, 4, 8
    target = cycle | arm

    def parity(s, a):
        return (s & a).bit_count() % 2

    for used in (True, False):
        for primary in ([False] if used else [False, True]):
            for pin in ([False] if used else [False, True]):
                for local in range(4) if primary else [0]:
                    base = request | arm | local
                    for rhs in (0, 1) if primary else [0]:
                        for flip in range(16):
                            star = [a ^ flip for a in range(16)
                                    if (pin or not parity(target if used else cycle, a))
                                    and (not primary or parity(base, a) == rhs)]
                            assert len(star) >= 4
                            slopes = {s for s in range(16)
                                      if len({parity(s, a) for a in star}) == 1}
                            assert (target in slopes) == used
                            if primary:
                                anchored = {min(s, s ^ cycle) for s in slopes
                                            if s & request}
                                assert anchored == {min(base, base ^ cycle)}
                            total += 1
    return total


if __name__ == "__main__":
    cases = queries = 0
    for k in range(4):
        for flat in range(1 << ((1 << k) - 1)):
            tables = [flat >> ((1 << j)-1) for j in range(k)]
            for m in range(1, 8):
                for q in range(m):
                    queries += trial(tables, m, q, True)
                    cases += 1
    print("complete searches", cases, "individual comparisons", queries)
    rng = Random(2728)
    for _ in range(500):
        k, m = rng.randrange(4, 9), rng.randrange(1, 70)
        trial([rng.getrandbits(1 << j) for j in range(k)], m, rng.randrange(m), False)
    print("larger searches", 500, "local switches and flips", switches())
