"""Finite controls on the leaf menus. Unchanged routing rows are suppressed."""
from functools import cache
from itertools import combinations, product

# Copy on an 8-cycle. Edges with the same parity form a matching.
# Menus are bit masks of enabled tuple ports, including the fixed private pin.
EDGES = range(8)
MATCH = (range(0, 8, 2), range(1, 8, 2))
BOTH = 3


def xor(a, b):
    return sum(1 << i for i in {u ^ v for u, v in product((0, 1), repeat=2)
                                 if a & (1 << u) and b & (1 << v)})


@cache
def base(z):
    info = tuple(1 << (z >> i & 1) for i in EDGES)
    ordinary = tuple(xor(info[i], info[i - 1]) for i in EDGES)
    return info + ordinary + (1 << (z.bit_count() % 2),)


def extend(x, indices):
    return tuple(BOTH if i in indices else m for i, m in enumerate(x))


@cache
def tree(menu, b):
    """One matching tree on these menus. Nonmatching leaf copies are fresh."""
    info, pins, common = menu[:8], menu[8:16], menu[16]
    total = 1  # singleton zero
    for i in EDGES:
        contribution = info[i]
        if i % 2 == b:
            for j, other in ((i, i - 1), ((i + 1) % 8, (i + 1) % 8)):
                contribution &= xor(pins[j], info[other])
        total = xor(total, contribution)
    return bool(total & common)


def report(mask):
    # The exterior equality link (the last two pins) is outside the filter.
    rows, _ = mask
    ok = all(tree(rows[i:i + 17], b) for i in (0, 17) for b in (0, 1))
    return not ok, ok


def make(past, current, end=1):
    rows = past + current + (1, end)
    j = rows.count(BOTH)
    # Suppress the fixed w_0 ports in the weight calculation. All exterior
    # additions are initial segments of a single ordered list.
    weight_delta = j + j // 2 + j * j
    return rows, weight_delta - j


def inside(a, b):
    return a[1] <= b[1] and all((x & y) == x for x, y in zip(a[0], b[0], strict=True))


def add(x, y):
    return tuple(a | b for a, b in zip(x, y, strict=True))


def splice():
    odd = even = 0
    for b, matching in enumerate(MATCH):
        for k in (1, 2, 3):
            flips = [sum(1 << i for i in seq) for seq in combinations(matching, k)]
            for f, e in product(flips, repeat=2):
                if f == e:
                    continue
                delta = (f & ~e).bit_count()
                for z in range(256):
                    # History choices on a previous copy depend on the fresh bits.
                    x, y = z ^ f, z ^ e
                    prior = base(173)
                    a = extend(prior, {x % 8, 8 + ((x >> 4) % 8)})
                    d = extend(prior, {y % 8})
                    united = add(a, d)
                    left, right = make(a, base(x)), make(d, base(y))
                    merged = add(base(x), base(y))
                    top = make(united, merged)
                    assert top[0].count(BOTH) == united.count(BOTH) + 6 * delta
                    assert inside(left, top) and inside(right, top)
                    assert report(left) == report(right) == report(top) == (False, True)
                    mixed = list(merged)
                    for i in matching:
                        if (f ^ e) >> i & 1:
                            pin = 8 + ((i + (f >> i & 1)) % 8)
                            mixed[pin] = base(z)[pin]
                            assert mixed[pin] == base(y if f >> i & 1 else x)[pin]
                    mixed = tuple(mixed)
                    low = make(united, mixed)
                    assert inside(low, top) and not inside(left, low) and not inside(right, low)
                    assert low[0].count(BOTH) == united.count(BOTH) + 4 * delta
                    assert left[1] <= low[1] and right[1] <= low[1]
                    if delta % 2:
                        odd += 1
                        assert not tree(mixed, b)
                        assert report(low) == (True, False)
                    else:
                        even += 1
                        witness = make(prior, base(z ^ (e & f)))
                        assert inside(witness, low) and report(low) == (False, True)
                    external = make(united, merged, 2)
                    assert not (external[0][-1] & external[0][-2])
                    assert report(external) == (False, True)
    assert odd > 0 and even > 0
    print("odd detected, even witnessed, exterior mismatches passed", odd, even, odd + even)


def monotone_tables(n):
    """All monotone truth tables on n inputs, with the raw bit first."""
    for table in product((0, 1), repeat=1 << n):
        if all(table[i] <= table[i | (1 << j)]
               for i in range(1 << n) for j in range(n)):
            yield table


def word(gates, raw):
    index = raw
    for i, gate in enumerate(gates, 1):
        index |= (1 - gate[index]) << i
    return index >> 1


def dominance():
    total = certified = uncertified_failure = 0
    # One raw bit goes from 0 on Y to 1 on W. Each of three ordered NOTs
    # can see this bit and any earlier NOT outputs via a positive function.
    for gates in product(*(monotone_tables(i) for i in (1, 2, 3))):
        total += 1
        pred = [{j for j in range(i) if any(row != gate[x ^ (2 << j)]
                                            for x, row in enumerate(gate))}
                for i, gate in enumerate(gates)]
        upstream = set.union(*pred)
        old, actual = word(gates, 1), word(gates, 0)
        # On Y supply the W prefix to the upstream gates. Test exactly
        # the additional roots required to be high in the joint proof.
        good = all(old & (1 << i) or gates[i][(old % (1 << i)) << 1] for i in upstream)
        if good:
            certified += 1
            assert actual & old == old
            assert all(not ((actual ^ old) & (1 << i)) for i in upstream)
        elif actual & old != old:
            uncertified_failure += 1
    assert total == 3 * 6 * 20 and certified and uncertified_failure
    print("ordered triples, certified, failures without certificates",
          total, certified, uncertified_failure)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    splice()
    dominance()
