"""Physical print checks for the eight-stage device on short synthetic tables.

L is the length of the independent address fixture. The assignment's
full length uses the same rows with exponentially more bank slots.
"""

from collections import Counter
from itertools import product


def groups(mask):
    return {i for i in range(4) if mask >> i & 1}


def keep(mask, t):
    present = groups(mask)
    if not present:
        present = {0}
    d = min(present)
    return t < 2*d+1 or any(i > d and t == 2*i+1 for i in present)


def layout(m, L, D, remove, large):
    """All name codes are one-based, with 0 denoting null."""
    R, B = m+6, 1 << L
    P = ((8*R+16+B-1)//B)*B
    M = P + 14*B
    ell = M.bit_length()
    U = lambda s: P+(2*s-2)*B
    V = lambda s: P+(2*s-1)*B
    x = {(5, 6+j): 2+j for j in range(m-1)}
    free = iter(range(m+1, P))
    for i in range(1, 9):
        for r in range(R):
            if (i, r) not in x:
                x[i, r] = next(free)
    z = {s: next(free) for s in range(1, 8)}
    e = {s+(large == 1): U(s) for s in range(1, 8)}
    e[8 if large == 0 else 1] = next(free)
    assert len({1, *x.values(), *z.values(), *e.values()}) == 8*R+16
    rows = [[0]*(M+1) for _ in range(2)]
    written = set()
    # For comparing every printed bit to the all-zero address.
    variable = {}

    def emit(side, pos, names, function):
        assert (side, pos) not in written
        written.add((side, pos))
        assert 0 < pos <= M and len(names) <= 2
        assert all(0 < i <= M for i in names)
        ordered = sorted(names)
        assert len(set(ordered)) == len(ordered)
        out = len(names) << (2*ell)
        for j, name in enumerate(ordered):
            out |= name << (j*ell)
        for index in range(1 << len(names)):
            args = [(index >> ordered.index(name)) & 1 for name in names]
            out |= int(function(*args)) << (2*ell+2+index)
        rows[side][pos] = out

    copy = lambda a: a
    one = lambda: 1
    both = lambda a, b: a & b
    diff = lambda a, b: a ^ b
    first_only = lambda a, b: a & (1-b)
    for r in range(R):
        emit(0, x[1, r], [], one)
        for i in range(1, 8):
            if i > 1 and r == 0:
                emit(0, x[i+1, 0], [x[i, 0], x[i-1, 0]], both)
            else:
                emit(0, x[i+1, r], [x[i, r]], copy)
            emit(1, x[i, r], [x[i+1, (r+1) % R]], copy)
    emit(0, 1, [x[2, 1], x[6, 1]], diff)
    emit(1, 1, [x[4, 1], x[8, 1]], diff)
    emit(0, e[1], [x[1, 3]], lambda a: 1-a)
    for i in range(2, 9):
        emit(0, e[i], [x[i-1, 2], x[i, 3]], first_only)
    for i in range(1, 7):
        emit(1, e[i], [x[i+1, 4], x[i+2, 5]], first_only)
    emit(1, e[7], [x[8, 4]], copy)
    for s in range(1, 8):
        emit(large, z[s], [z[s]], copy)
        emit(1-large, z[s], [V(s)+D, z[s]], first_only)
        variable[1-large, z[s]] = ell  # second field
        for j in range(B):
            emit(large, V(s)+j, [U(s)+(j ^ D)], lambda a: a & remove(s, j))
            variable[large, V(s)+j] = 0  # first field

    canonical = []
    for t in range(9):
        w = {k for (i, _), k in x.items() if i <= t}
        if t:
            w.add(e[t])
        if 3 <= t < 7:
            w.add(1)
        canonical.append(frozenset(w))
    assert not canonical[0] and len(set(canonical)) == 9
    return rows, variable, canonical


def decode(rows):
    M = len(rows)-1
    ell = M.bit_length()
    mask = (1 << ell)-1
    count = Counter()
    gates = []
    for pos in range(1, M+1):
        row = rows[pos]
        a, b = row & mask, (row >> ell) & mask
        arity, table = row >> (2*ell) & 3, row >> (2*ell+2)
        assert 0 <= a <= M and 0 <= b <= M
        assert arity == int(a > 0) + int(b > 0)
        assert b == 0 or 0 < a < b
        assert table < 1 << (1 << arity)
        if a:
            count[a] += 1
        if b:
            count[b] += 1
        if table:
            gates.append((pos, a, b, table))

    def apply(w):
        return frozenset(pos for pos, a, b, table in gates
                         if table >> (int(a in w)+2*int(b in w)) & 1)
    return count, apply


def check(m, L, remove, masks):
    B, R = 1 << L, m+6
    total = 0
    for large in (0, 1):
        baseline, fields, canonical = layout(m, L, 0, remove, large)
        assert Counter(side for side, _ in fields) == {large: 7*B, 1-large: 7}
        for D in range(B):
            rows, variable, w = layout(m, L, D, remove, large)
            assert fields == variable and w == canonical
            for side in (0, 1):
                for i, word in enumerate(rows[side]):
                    shift = fields.get((side, i))
                    expected = 0 if shift is None else D << shift
                    assert word ^ baseline[side][i] == expected
            f_use, f = decode(rows[0])
            g_use, g = decode(rows[1])
            assert max((f_use+g_use).values()) == 3
            counts = (sum(f_use.values()), sum(g_use.values()))
            assert counts == ((7*R+30+7*B, 7*R+29) if large == 0 else
                              (7*R+37, 7*R+22+7*B))
            assert f(w[0]) == w[1] and g(w[1]) == g(w[0]) == w[0]
            expected = {(t, t+1) for t in range(8) if not t or not remove(t, D)}
            heads = [f(x) for x in w]
            tails = [g(y) for y in w]
            actual = {(i, j) for i, y in enumerate(heads)
                      for j, x in enumerate(tails) if y == w[j] and x == w[i]}
            assert actual == expected
            # Check the two full composition tests even for deleted steps.
            for i in range(9):
                assert (g(heads[i]) == w[i]) == ((i, i+1) in expected)
                assert (f(tails[i]) == w[i]) == ((i-1, i) in expected)
            if masks:
                p = groups(D) or {0}
                sinks = {j for _, j in actual} - {i for i, _ in actual}
                sources = {i for i, _ in actual} - {j for _, j in actual} - {0}
                assert {(j-1)//2 for j in sinks} == p
                assert {(j-1)//2 for j in sources} == p - {min(p)}
                for j in sinks | sources:
                    group = (j-1)//2
                    label = [int(k in w[j]) for k in range(1, m+1)]
                    assert label == [int(group in (1, 2))] + [int(group >= 2)]*(m-1)
            total += 1
    return total


def local_checks():
    links = 0
    for R in range(6, 10):
        for prev in (0, 1):
            for x in product((0, 1), repeat=R):
                y = (prev & x[0],) + x[1:]
                assert (x == y[1:]+y[:1]) == (len(set(x)) == 1 and x[0] <= prev)
                links += 1
    for test in (0, 1):
        possible = [(a, b) for a, b in product((0, 1), repeat=2)
                    if b == a and a == (test & (1-b))]
        assert possible == ([] if test else [(0, 0)])
    return links


if __name__ == '__main__':
    print('copy links including corrupt assignments', local_checks())
    print('arbitrary edge masks, both directions',
          check(5, 7, lambda s, D: (D >> (s-1)) & 1, False))
    for m in (1, 2, 5, 100):
        print('readable width', m, 'group masks, both directions',
              check(m, 4, lambda s, D: int(not keep(D, s)), True))
