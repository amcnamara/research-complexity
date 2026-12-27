"""Euler labels and bit-by-bit replay with a tested pair of extremes."""

from itertools import product


def edge(src, y):
    old_b, x, phase, h = src
    b = old_b[0] ^ x[1] ^ 1
    i = h if phase == h % 2 else h-1
    if (x+(y,))[i+1] not in (x[0], y):
        h = 2*i+1-h
    assert 0 <= h < len(x)
    return b, (old_b[1:]+(b,), x[1:]+(y,), 1-phase, h)


def root(d):
    return ((1,)*d, (1,)*d+(0,), 0, d)


def tour(d):
    pending = [root(d)]
    used = {}
    steps = []
    while pending:
        v = pending[-1]
        y = used.get(v, 0)
        if y < 2:
            used[v] = y+1
            pending.append(edge(v, y)[1])
        else:
            steps.append(pending.pop())
    assert len(used) == 4*(d+1)*4**d and min(used.values()) == 2
    steps.reverse()
    assert steps[0] == steps[-1] == root(d)
    return tuple(k for v in steps[1:] for k in (v[0][-1], v[1][-1]))


def reset(word, t, p, l, b):
    """One bit of each b,x block is already in the state."""
    assert t <= p <= l and (p-t) % 2 == (l-p) % 2 == 0
    assert b == [word[i-1] for i in (t, p, l)] and b[2] == 0
    width = l-t
    while b[1]:
        p += 2
        assert p <= l
        b[1] = word[p-1]
    if b[0] == 0:
        return "zero"
    h = p-t
    while b[0]:
        for _ in range(2):
            if word[p] != 1:
                return "wrong"
            t += 1
            p += 1
            assert max(l, p) - t <= width
        b[0] = word[t-1]
    if t != l:
        return "false"
    assert p-t == h == width and all(word[t:p])
    return "true"


def exhaustive():
    counts = dict.fromkeys(("zero", "wrong", "false", "true"), 0)
    for d in range(1, 8):
        for bs in product(range(2), repeat=d):
            for out in product(range(2), repeat=d):
                first = tuple(k for a in bs+(0,) for k in (a, 1))
                second = tuple(k for a in out for k in (a, 1))
                for h in range(d+1):
                    result = reset(first+second, 1, 2*h+1, 2*d+1, [bs[0], (bs+(0,))[h], 0])
                    counts[result] += 1
                    assert (result == "true") == (all(bs) and all(out))
    return counts


def replay(d):
    bits = tour(d)
    # Start at the all-one completed width. The last block of the
    # newly aligned queue uses the zero that signalled the tour.
    word = (1,)*(2*d)+(0,)+bits+(0,)+(1,)*(2*d+1)
    t, p, l = 0, 2*d, 0
    while word[l]:
        l += 1
    assert l == p
    t, p, l = t+2, p+2, l+2
    rear, middle, phase, odd = 1, 0, 0, d % 2
    seen = set()
    ticks = 0
    rich = 0
    pairs = {(0, 0), (0, 1), (1, 0), (1, 1)}

    def record(state):
        assert t <= p <= l and l-t == 2*d
        key = bytes(state + (p-t,) + word[t:l+1])
        assert key not in seen
        seen.add(key)

    while True:
        b = [word[i-1] for i in (t, p, l)]
        assert (p-t)//2 % 2 == odd
        assert word[t-2] == rear and word[p-2] == middle
        old = (rear, middle, phase, odd, *b)
        record(old)
        if b[0] ^ word[t] ^ 1 != b[2]:
            break
        rich += all(pairs <= set(zip(word[a:z], word[a+1:z])) for a, z in ((t, p), (p, l)))
        lower = phase == odd
        value = word[p] if lower else middle
        swap = value not in (rear, word[l])
        moves = (2 if lower else 0) if swap else 1
        # Preserve every old record bit that will fall off the left end.
        old_t = word[t]
        if moves == 2:
            p += 1
            record(old + (moves, 1))
            p += 1
            record(old + (moves, 2))
        if moves:
            middle = word[p]
        t, p, l = t+1, p+bool(moves), l+1
        record(old + (moves, 3, old_t))
        t, p, l = t+1, p+bool(moves), l+1
        rear, phase, odd = old_t, 1-phase, odd ^ swap
        ticks += 1

    assert ticks == 8*(d+1)*4**d
    assert p == l and b[2] == 0 and word[l] == 1
    assert reset(word, t, p, l, b) == "true"
    return ticks, len(seen), rich


if __name__ == "__main__":
    assert __debug__
    print("exit cases", exhaustive())
    print("d ticks records rich")
    for size in (3, 5, 7):
        print(size, *replay(size))
