"""Finite checks of the hour-two prefix and single-interval construction."""

from itertools import product


def check(n, r):
    d, h = n - r, 1 << n
    length, size = h + 2 * n, 1 << d
    low = max(0, d.bit_length() - 2)
    block = 1 << low
    assert max(d - low, block) <= d - low + 1
    origins = {}
    starts = set()
    for i in range(h):
        schedule = []
        for k in range(1, r + 1):
            schedule.append(("i", k))
            half = 1 << (n - k)
            j = len(schedule) - (2 * k - 1)
            bit = (i // half) % 2
            while j % (2 * half) != bit * half:
                assert j < h
                schedule.append(("v", j))
                j += 1
            schedule.append(("x", k))
        group, rest = divmod(i, size)
        start = len(schedule)
        assert start == 2*r + group*size
        schedule.extend(("x", k) for k in range(r + 1, n + 1))
        # On the diagonal the suffix of x names precisely this block.
        name, offset = divmod(rest, block)
        saved = []
        for j in range(size):
            slot = group*size + j
            schedule.append(("v", slot))
            if j // block == name:
                saved.append(slot)
        schedule.extend(("i", k) for k in range(r + 1, n + 1))
        for layer in range(start, len(schedule)):
            key = (layer, group % 2)
            assert origins.setdefault(key, group) == group
        assert saved[offset] == i
        assert len(schedule) == 2*n + (group + 1)*size
        schedule.extend(("v", j) for j in range((group + 1)*size, h))
        assert len(schedule) == len(set(schedule)) == length
        for t, (wire, _) in enumerate(schedule):
            if wire == "v" and (not t or schedule[t-1][0] != "v"):
                starts.add(t)
    assert len(starts) <= (1 if r == 0 else 3 * (1 << r) - 2)
    return h, len(starts)


def equality():
    # Every nonzero difference has exactly one quarter false matches.
    tested = 0
    for d in range(1, 6):
        for diff in range(1, 1 << d):
            hits = 0
            for seed in product(range(4), repeat=d):
                tag = 0
                for j, v in enumerate(seed):
                    if diff >> j & 1:
                        tag ^= v
                hits += tag == 0
            assert 4 * hits == 4**d
            tested += 1
    return tested


if __name__ == "__main__":
    counts = [check(n, r) for n in range(1, 9) for r in range(n)]
    print("Splits", len(counts), "address schedules", sum(x for x, _ in counts))
    print("Start counts at n=8", [j for _, j in counts[-8:]])
    print("Nonzero suffix differences", equality())
