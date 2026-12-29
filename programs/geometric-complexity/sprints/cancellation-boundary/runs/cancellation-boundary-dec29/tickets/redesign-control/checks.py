"""Exact checks on small independent blocks, unrelated to unrestricted mixed scores."""

from collections import Counter
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def read(letter, visible, coupled, scale=1):
    """Physical letter (b,u1,u2,u3,s,e). The last bit switches state."""
    b, u, v, w, s, e = letter
    t = e ^ (b & s) if coupled else e
    z = (b * u + scale * s, b * v, b * w + scale * t)
    return (b, u, v, w) + z[:2 + visible]


def xor_score(score):
    """Twice the pulled-back product score in XOR coordinates."""
    c = [2 * a for a in score[:4]]
    for j, a in enumerate(score[4:]):
        c[0] += a
        c[j + 1] += a
        c.append(-a)
    return tuple(c)


def xor_image(y):
    return y[:4] + tuple(y[0] + y[j + 1] - 2 * z for j, z in enumerate(y[4:]))


def table(visible, coupled, scale=1):
    return Counter(read(a, visible, coupled, scale) for a in bits(6))


def check_prices():
    count = ties = 0
    for visible in (False, True):
        for scale in (1, 17):
            plain = table(visible, False, scale)
            other = table(visible, True, scale)
            assert plain == other
            assert set(plain.values()) == {1 if visible else 2}
            core = {read((*p, 0, 0), visible, False) for p in bits(4)}
            shifts = {read((0, 0, 0, 0, s, e), visible, False, scale)
                      for s, e in bits(2)}
            for c in product((-1, 0, 1), repeat=6 + visible):
                count += 1
                left = {x: dot(x, c) for x in core}
                right = {a: dot(a, c) for a in shifts}
                l, r = max(left.values()), max(right.values())
                expected = {tuple(j + k for j, k in zip(x, a, strict=True))
                            for x in core if left[x] == l
                            for a in shifts if right[a] == r}
                pulled = xor_score(c)
                actual = set()
                for y in other:
                    v = dot(y, c)
                    assert 2 * v == dot(xor_image(y), pulled)
                    assert v <= l + r
                    if v == l + r:
                        actual.add(y)
                assert actual == expected
                ties += len(actual) > 1
            # Every full label is exposed. Every nonnegativity inequality
            # is needed: use a parallel arc with one port choice changed.
            if visible:
                for a in bits(6):
                    y = read(a, True, True, scale)
                    b, u, v, w, s, e = a
                    t = e ^ (b & s)
                    c = tuple(3 * (2 * x - 1) for x in a[:4]) + (2*s-1, 0, 2*t-1)
                    assert all(dot(c, y) > dot(c, z) for z in other if z != y)
                    z = read((b, u, 1-v, w, s, e), True, True, scale)
                    assert 2 * dot(c, y) - dot(c, z) > max(dot(c, q) for q in other)
    print("signed block prices", count, "with ties", ties)


def check_exposure():
    for x, s in bits(2):
        c = (2*x-1, -1, 0, 0, 2*s-1, 0, -1)
        assert sum(map(abs, c)) == 4
        for scale in (1, 17):
            target = read((x, 0, 0, 0, s, 0), True, False, scale)
            for a in bits(6):
                b, _, _, _, u, e = a
                t = e ^ (b & u)
                loss = dot(c, target) - dot(c, read(a, True, True, scale))
                assert loss >= int((b, u, t) != (x, s, 0))


def check_matching():
    # The full 16-option selector has a forced sink-to-source edge,
    # two edges on the chosen path and a diagonal on every unused option.
    letters = list(bits(4))
    incidence = {}
    for p in letters:
        vector = (1,) + tuple(int(i == p) for i in letters for _ in range(2))
        incidence[p] = vector + tuple(int(i != p) for i in letters)
        assert len(incidence[p]) == 49 and sum(incidence[p]) == 18
    for j in (1, 3):
        # Signed four-matching direction, in actual edge coordinates.
        e = tuple(int(i == j) for i in range(1, 4))
        d = tuple(a - b - c + z for a, b, c, z in zip(
            incidence[(1, *e)], incidence[(1, 0, 0, 0)],
            incidence[(0, *e)], incidence[(0, 0, 0, 0)], strict=True))
        for i in range(7):
            obs = [read((*p, 0, 0), True, False)[i] for p in letters]
            assert dot(d[1:33:2], obs) == int(i == j + 3)

    # Independently enumerate perfect matchings by unused right columns
    # in the subdivided graph for one and two layers.
    for m in (1, 2):
        terminal = (m, 0)
        source = (0, 0)
        rows = {terminal: [source]}
        for i in range(m):
            for state in range(1 + (i > 0)):
                v = (i, state)
                rows[v] = [] if v == source else [v]
                for a in bits(6):
                    mid = (i, state, a)
                    nxt = (i+1, state ^ a[-1]) if i+1 < m else terminal
                    rows[v].append(mid)
                    rows[mid] = [mid, nxt]
        size = 64 * (2*m - 1)
        assert len(rows) == size + 2*m
        assert sum(map(len, rows.values())) == 3*size + 2*m-1
        # Process the forced row then each layer and all its midpoint rows.
        order = [terminal] + sorted(v for v in rows if v != terminal)
        outcomes = Counter()
        used = set()
        path = []

        def enumerate_rows(j):
            if j == len(order):
                assert len(path) == m
                outcomes[tuple(read(a, True, True) for a in path)] += 1
                return
            v = order[j]
            for w in rows[v]:
                if w in used:
                    continue
                # In this order all other rows incident to the current
                # right column have already been assigned.
                if v not in (source, terminal) and v not in used and w != v:
                    continue
                take = len(v) == 2 and len(w) == 3
                if take:
                    path.append(w[2])
                used.add(w)
                enumerate_rows(j+1)
                used.remove(w)
                if take:
                    path.pop()

        enumerate_rows(0)
        assert outcomes == Counter(product(table(True, False), repeat=m))
        print("layers", m, "perfect matchings", sum(outcomes.values()))


def check_flow(mask, x, s, t, length):
    """Check common-domain columns. length=0 uses the first hidden reset.
    A positive length averages the indicated initial visible resets.
    All masses are integers with denominator 2*max(1,length).
    """
    k = next((i for i, show in enumerate(mask) if not show), len(mask))
    assert 0 <= length <= k
    h = length or k
    denom = 2 * max(1, length)
    incoming = [denom, 0]
    parity = 0
    prefix = 0
    for i, (show, b, a, tbit) in enumerate(zip(mask, x, s, t, strict=True)):
        masses = Counter()
        switch = tbit ^ (b & a)
        if i < h:
            # The prefix domain state only needs s history and parity of t.
            p = parity ^ (dot(x[:i], s[:i]) % 2)
            assert p == prefix
            if length:
                masses[p, switch] += 2 * (length - i - 1)
                masses[p, 0] += 1
                masses[p, 1] += 1
                for q in (0, 1):
                    masses[q, switch] += i
            else:
                masses[p, switch] += 2
            parity ^= tbit
            prefix ^= switch
        elif i == h and not length:
            assert not show
            masses[prefix, 0] = masses[prefix, 1] = 1
        else:
            masses[0, switch] = masses[1, switch] = denom // 2
        after = [0, 0]
        got = [0] * (6 + show)
        for (q, e), mass in masses.items():
            incoming[q] -= mass
            after[q ^ e] += mass
            letter = (b, i % 2, 1-b, a, a, e)
            for j, value in enumerate(read(letter, show, True)):
                got[j] += mass * value
        assert incoming == [0, 0]
        incoming = after
        expected = read((b, i % 2, 1-b, a, a, tbit), show, False)
        errors = [abs(y - denom*z) for y, z in zip(got, expected, strict=True)]
        assert sum(errors) == int(i < length)
        if i < length:
            assert errors[-1] == 1


def check_masks():
    m = 4
    count = 0
    for mask in bits(m):
        k = next((i for i, show in enumerate(mask) if not show), m)
        for x, s, t in product(bits(m), bits(m), bits(m)):
            if any(b and not a for a, b in zip(mask, t, strict=True)):
                continue
            for length in range(k+1):
                check_flow(mask, x, s, t, length)
                count += 1
    print("visibility masks", 2**m, "exact or approximate witness tests", count)

    for k in range(1, 8):
        rows = [[(-1)**dot(x, s) for s in bits(k)] for x in bits(k)]
        for i, row in enumerate(rows):
            for j, other in enumerate(rows):
                assert dot(row, other) == (2**k if i == j else 0)
    print("Walsh Gram checks through", k, "bits")


if __name__ == "__main__":
    check_prices()
    check_exposure()
    check_matching()
    check_masks()
