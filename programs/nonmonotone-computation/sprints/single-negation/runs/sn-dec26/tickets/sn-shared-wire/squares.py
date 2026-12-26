"""Exhaustive checks on the Boolean cube for the two-face certificate."""

from itertools import combinations


def positive(n):
    """All upward subsets, built from ordered lower and upper sections."""
    if not n:
        return [frozenset(), frozenset({0})]
    prev = positive(n-1)
    return [lo | frozenset(x + (1 << (n-1)) for x in hi)
            for lo in prev for hi in prev if lo <= hi]


def marked(w, bits):
    # Report the direction masks, the missing value on them and the three words.
    for i, j in combinations(bits, 2):
        mask = i | j
        for x in sorted(w):
            val = x & mask
            if val not in (0, mask):
                continue
            if x ^ i in w and x ^ j in w and x ^ mask not in w:
                yield mask, mask ^ val, (x, x ^ i, x ^ j)


def faces(x, y):
    """Images of x when fixing an arbitrary set of bits of x."""
    change = x ^ y
    move = change
    while True:
        yield x ^ move
        if not move:
            break
        move = (move-1) & change


def test(n):
    bits = [1 << i for i in range(n)]
    cube = range(1 << n)
    functions = positive(n)
    all_guards = (1 << len(functions)) - 1
    # A column gives the guard values at one input, one bit per guard.
    col = [sum(1 << j for j, g in enumerate(functions) if x in g) for x in cube]
    neighbors = [(x, x | i) for x in cube for i in bits if not x & i]
    pairs = whole = hereditary = repaired = guard_runs = 0
    first = None
    for a in functions:
        for d in functions:
            if not a <= d:
                continue
            pairs += 1
            w = d - a
            table = [all_guards if x in a else all_guards ^ col[x] if x in d else 0
                     for x in cube]
            legal = all_guards
            for x, y in neighbors:
                legal &= ~(table[x] & ~table[y])
            ups = {x: sum(i for i in bits if x | i in w) for x in w}
            needs = {x: sum(i for i in bits if x & ~i not in w) for x in w}
            triples = list(marked(w, bits))
            for b in cube:
                guard_runs += legal.bit_count()
                r = {x: (b & ups[x]) | (~b & needs[x]) for x in w}
                ok = all(r[x] in w for x in w)
                whole += ok
                # In a coordinate face the replies on remaining bits are unchanged.
                every = all(all(y in w for y in faces(x, r[x])) for x in w)
                active = [tr for mask, value, tr in triples if b & mask == value]
                assert every == (not active)
                hereditary += every
                if first is None and ok and not every:
                    first = (sorted(w), b)
                cover = set()
                for tr in active:
                    if cover.isdisjoint(tr):
                        cover.update(tr)
                assert all(cover.intersection(tr) for tr in active)
                repaired += not ok
                for x in cube:
                    # The base signal outside W is deliberately arbitrary.
                    ans = all_guards ^ col[r[x]] if x in w else 0
                    for z in cover:
                        if x & z in d:
                            ans |= all_guards ^ col[z]
                    for z in cover:
                        if x | z not in a:
                            ans &= ~col[z]
                    out = all_guards if x in a else ans if x in d else 0
                    assert not ((table[x] ^ out) & legal)
    print(f"{n} bits: {pairs} pairs, {pairs*(1<<n)} directions, {whole} whole, "
          f"{hereditary} all faces, {repaired} failing directions repaired, "
          f"{guard_runs} compatible guard cases")
    if first:
        print("whole test alone succeeds:", first)


if __name__ == "__main__":
    for n in range(1, 5):
        test(n)
