"""Finite checks of the OR comparison and the separate regular address encoding."""
from itertools import product

from paths import bit, downset, ends, lifted_columns, mod_rank


def check_or(k):
    full = (1 << k)-1
    size = 3*k
    # Side two. Use 1 for a false bit. P = w0*w1*w2 - w0*w1 - w0*w2.
    values = []
    labels = 0
    for z in range(1 << size):
        v, a, b = [(z >> (i*k)) & full for i in range(3)]
        root, left, right = [int(x == full) for x in (v, a, b)]
        value = root*(left*right - left - right)
        values.append(value)
        internal = [(i, j) for i in range(k) for j in range(k)
                    if v == full and not a >> i & 1 and not b >> j & 1]
        assert len(internal) == root*(k-a.bit_count())*(k-b.bit_count())
        assert bool(internal) == bool(root and not left and not right)
        assert left or right or v != full or internal
        if internal or v != full:
            assert value == 0
        labels += len(internal) + left + right + k-v.bit_count()
    for prime in (2, 3):
        for forced in [0, full << k, full << (2*k)]:
            columns = lifted_columns(values, size, 2, forced)
            expected = (1 << size) if not forced else 1 << k
            assert mod_rank(columns, prime) == expected
    print("OR side 2, k", k, "assignments", len(values), "valid labels", labels)


def check_hits(n, k, m):
    size = n*(n+1)//2
    block = (1 << k)-1
    count = 0
    for j in range(n):
        leaf = bit(j, n-1)
        support = {s ^ leaf for s in range(1 << size)
                   if ends(n, s) == (1 << j)}
        down = downset(size, support)
        grouped = downset(k*size, {sum(block << (k*i) for i in range(size)
                                                  if s >> i & 1) for s in support})
        for d in range(1 << (k*size)):
            hit = sum(1 << i for i in range(size) if (d >> (k*i)) & block)
            assert (hit in down) == (d in grouped)
            count += 1
        assert sum((m-1)**d.bit_count() for d in grouped) == \
               sum((m**k-1)**t.bit_count() for t in down)
    print("OR hit tests", n, k, m, count)


def split(matches, d, arity):
    """Input is in address-then-data order. A 1 means the forbidden bit matches."""
    if len(matches) == 3:
        return [1] if all(matches) else []
    a = arity*d
    blocks = (matches[0] & matches[1], *matches[2:-2], matches[-2] & matches[-1])
    if arity == 1:
        switches = [int(all(matches[:i])) for i in range(2, d)]
    else:
        switches = [int(all(matches[:i])) for i in range(2, a+1)]
        switches.append(1-blocks[-1])
    chain = [1, *switches, 0]
    assert len(switches) == len(matches)-3
    return [j for j, ok in enumerate(blocks, 1)
            if ok and chain[j-1] and not chain[j]]


def check_split():
    for d in (2, 3, 8):
        for arity in (1, 3):
            a = arity*d
            boundary = d-1 if arity == 1 else a
            # Prefixes matter only through the first mismatch. Enumerate all
            # prefixes for d <= 3 and all first-miss classes for d = 8.
            if d <= 3:
                prefixes = product((0, 1), repeat=a)
            else:
                prefixes = ((1,)*i + (0,)*(a-i) for i in range(a+1))
            tests = 0
            for prefix in prefixes:
                for data in product((0, 1), repeat=arity):
                    x = prefix + data
                    expected = [boundary] if all(x) else []
                    assert split(x, d, arity) == expected
                    tests += 1
            print("boundary tests", d, arity, tests)


def check_tables():
    """Actual inner address of the suffix switch, with dictionary of table bits."""
    count = 0
    for r in (1, 2, 3, 4):
        m = max(2, r*r+1)
        for y, z in product(range(1 << r), repeat=2):
            for a, b in product((0, 1), repeat=2):
                table = [int((y >> i & 1) != a or (z >> j & 1) != b)
                         for i in range(r) for j in range(r)] + [0]*(m-r*r)
                for i, j in product(range(r), repeat=2):
                    assert table[r*i+j] == 1 - (((y >> i & 1) == a)
                                                * ((z >> j & 1) == b))
                    count += 1
    print("table entries checked", count)


def check_resolutions(d):
    """Replay predetermined elimination on placeholder truth and address literals."""
    width = 3*(d+1)
    m = 1 << d
    a, b, c = [tuple(range(i*d+1, (i+1)*d+1)) for i in range(3)]
    x, y, z = range(3*d+1, 3*d+4)
    steps = 0

    def neq(group, key):
        return frozenset(-p if key >> i & 1 else p for i, p in enumerate(group))

    def resolve(l, r, pivot):
        nonlocal steps
        assert pivot in l and -pivot in r
        steps += 1
        out = (l-{pivot}) | (r-{-pivot})
        assert len({abs(t) for t in out}) == len(out) <= width
        return out

    def drop(rows, group):
        assert len(rows) == m
        for p in group:
            rows = [resolve(v, w, p) for v, w in zip(rows[::2], rows[1::2])]
        return rows[0]

    # Rows from different fixed data indices need no shared data symbol
    # except at the parent. Each child data literal disappears immediately.
    final = []
    for u in range(m):
        parent = neq(a, u) | {x}
        rows = []
        for v in range(m):
            left = neq(b, v) | {y}
            sub = []
            for w in range(m):
                right = neq(c, w) | {z}
                rule = parent | neq(b, v) | neq(c, w) | {-y, -z}
                assert len(rule) == width
                sub.append(resolve(right, resolve(left, rule, y), z))
            rows.append(drop(sub, c))
        out = drop(rows, b)
        assert out == parent
        final.append(resolve(out, neq(a, u) | {-x}, x))
    assert not drop(final, a)
    assert steps == 3*m**3 - m + 2*m - 1
    print("one internal rule and apex", m, "steps", steps)


if __name__ == "__main__":
    check_or(2)
    check_hits(3, 2, 2)
    check_hits(2, 3, 3)
    check_split()
    check_tables()
    for d in (2, 3, 4):
        check_resolutions(d)
