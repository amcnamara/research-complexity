"""Local verification of the rail construction on the unchanged pyramids.

Signals are false bits. A tuple of two numbers is a parity representative
pair whose XOR gives a truth bit. No partitions are computed.
"""
from itertools import permutations, product


def ordinary(w):
    return (1, w)


def mismatches(triple, word):
    x, y, z = triple
    a, b, c = word
    return (x != a, y[0] != b[0], y[1] != b[1], z != c)


def falls(miss, switches):
    full = (1, *switches, 0)
    return [i for i in range(4) if not miss[i] and full[i] and not full[i+1]]


def single(i):
    return tuple(int(j < i) for j in range(3))


def local():
    tests = special = 0
    for perm in permutations(range(3)):
        parent = perm.index(0)

        def order(x):
            return tuple(x[i] for i in perm)

        for choices in product((0, 1), repeat=3):
            # Parent false means equal entries. Children true means unequal.
            a, b, c = choices
            word = order(((a, a), (b, 1-b), (c, 1-c)))
            fixed = (0, 1, 3)
            bad = [j for j, i in enumerate(fixed) if not word[j][0]]
            for w, x, y in product((0, 1), repeat=3):
                miss = mismatches(order([ordinary(t) for t in (w, x, y)]), word)
                if bad:
                    switches = single(fixed[bad[0]])
                else:
                    switches = (int(not miss[0]), int(not miss[0]), int(miss[-1]))
                result = falls(miss, switches)
                assert bool(result) == (not bad and w == 1 and x == y == 0)
                assert len(result) <= 1
                tests += 1

            # Each row records just one trigger and the complete mismatch vector.
            for case in ("in0", "in1", "out"):
                for side in (1, 2):
                    rows = []
                    for u, v in ((0, 0), (0, 1), (1, 0)):
                        center = (u, 1-v)
                        if case == "out":
                            triple = [center, ordinary(v), ordinary(u)]
                            t = u if word[parent] == (1, 1) else v
                        else:
                            signal = u if case == "in0" else v
                            triple = [ordinary(signal), center, ordinary(0)]
                            t = signal if word[parent] == (1, 1) else 0
                        if side == 2:
                            triple[1], triple[2] = triple[2], triple[1]
                        rows.append((t, mismatches(order(triple), word)))
                    chosen = []
                    for trigger in (0, 1):
                        i = next(i for i in range(4)
                                 if all(m[i] for t, m in rows if t == trigger))
                        chosen.append(single(i))
                    for t, miss in rows:
                        assert not falls(miss, chosen[t])
                        special += 1
    print("ordinary triple tests", tests, "incident on center", special)


def stable_swaps(items, key, compatible):
    swaps = []
    data = list(items)
    for j in range(1, len(data)):
        while j and key(data[j-1]) > key(data[j]):
            a, b = data[j-1:j+1]
            assert compatible(a, b)
            swaps.append((j-1, a, b))
            data[j-1], data[j] = b, a
            j -= 1
    assert data == sorted(items, key=key)
    return data, swaps


def layout(m):
    tuples = list(product(range(m), repeat=3))
    slots = [(t, side) for t in tuples for side in (0, 1)]

    def key(item):
        t, side = item
        return side, t[side+1]

    out, swaps = stable_swaps(slots, key, lambda a, b: a[0] != b[0])
    assert [key(item) for item in out] == [
        (s, i) for s in (0, 1) for i in range(m) for _ in range(m*m)]
    blocks = [(s, i) for s in (0, 1) for i in range(m)]
    _, arrivals = stable_swaps(blocks, lambda a: a[1], lambda a, b: a[1] != b[1])
    # Every gate can have any three selected false bits. All unselected slots
    # are zero whatever the unused table entries.
    count = 0
    for active in tuples:
        for w, x, y in product((0, 1), repeat=3):
            failed = []
            values = {}
            for t in tuples:
                src = int(t == active)*w
                left, right = int(t == active)*x, int(t == active)*y
                if src and not left and not right:
                    failed.append(t)
                values[t, 0], values[t, 1] = left, right
            assert failed == ([active] if w and not x and not y else [])
            for _, r, s in swaps:
                u, v = values[r], values[s]
                assert u*v == 0
                direct = (0, (x, y)[r[1]], (x, y)[s[1]])
                chosen = 1 if r[0] == active else 2 if s[0] == active else 0
                assert direct[chosen] == 1-((u ^ (1-v))) == u+v
            for side, addr in blocks:
                assert max(values[item] for item in out if key(item) == (side, addr)) == \
                       (x, y)[side]*int(addr == active[side+1])
            count += 1
    print("alphabet", m, "local inputs", count, "fork swaps", len(swaps),
          "arrival swaps", len(arrivals))


def route(p, q, length):
    # Odd ports at p, q. Round the linear interpolation down to
    # parity 1+j. Difference between consecutive values must be one.
    return [p+j + 2*(j*(q-p-length)//(2*length)) for j in range(length+1)]


def ports():
    count = 0
    for ell in range(2, 26, 2):
        for speed in range(-ell, ell+1, 2):
            x = route(1, 1+speed, ell)
            assert x[0] == 1 and x[-1] == 1+speed
            assert all(abs(u-v) == 1 for u, v in zip(x, x[1:]))
            for d in range(2, 19, 2):
                for velocity in range(-ell, ell+1, 2):
                    if d + velocity-speed >= 2:
                        y = route(1+d, 1+d+velocity, ell)
                        assert all(b-a >= 2 for a, b in zip(x, y))
                        count += 1
    print("parallel port tests", count)


if __name__ == "__main__":
    local()
    ports()
    for alphabet in (2, 3, 4):
        layout(alphabet)
