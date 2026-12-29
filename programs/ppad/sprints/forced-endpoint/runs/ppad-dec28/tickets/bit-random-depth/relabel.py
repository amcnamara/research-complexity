"""Scramble the layout, then identify its sparse support by name prefixes."""
from collections import defaultdict
from random import Random
from physical import model


def scramble(layout, pairs, relabel):
    shuffled = {}
    for (side, a), (args, table) in layout.records(pairs).items():
        def fn(*x, table=table):
            return table[sum(b << i for i, b in enumerate(reversed(x)))]
        r = model.row(tuple(relabel[b] for b in args), fn)
        shuffled[side, relabel[a]] = model.round_trip(r, layout.m.bit_length())
    return shuffled


def regions(rec):
    # The effective tables are given. Unlisted positions are zero on both maps.
    return {a for (_, a), (_, t) in rec.items() if any(t)}


def semantic(m, rec, seed):
    rng = Random(seed)
    domain = regions(rec)
    xor = (0, 1, 1, 0)
    live = set()
    short = False
    trials = 0
    for (side, a), r in rec.items():
        if side or r[1] != xor:
            continue
        while True:
            trials += 1
            assert trials < 36*m
            w = rng.getrandbits(m)
            high = model.value(r, lambda j: int(j in domain) & (w >> (j-1) & 1))
            low = model.value(r, lambda j: int(j not in domain) & (w >> (j-1) & 1))
            assert not (high and low)
            if high or low:
                break
        if high:
            if rec[1, a][1] == xor:
                live.add(a)
            else:
                short = True
    clock = {a for (s, a), (_, t) in rec.items() if s == 1 and t == (0, 1)}
    guard = {a for (s, a), (_, t) in rec.items() if s == 0 and t == xor
             and rec[1, a][1] != xor}
    for (s, a), r in rec.items():
        if s == 0 and r[1] == (0, 1) and rec[1, a] == model.ZERO:
            if model.value(r, lambda j: int(j in guard)) == 0:
                clock.add(a)
        if s == 0 and r[1] == (0, 0, 0, 1):
            clock.add(a)
    return short, live, clock


def printed(m, rec, width):
    # The only hidden access sites below are reveal(), counting one prefix
    # or one entire field bit-by-bit. Requests for already read bits are free.
    ell = m.bit_length()
    t = min(ell, (width*ell).bit_length())
    tails = set()
    charged = set()

    def reveal(key, i, length):
        charged.update((key, i, j) for j in range(length))
        return rec[key][0][i] >> (ell-length)

    buckets = defaultdict(list)
    for key, (names, table) in rec.items():
        if key[0] == 0 and table[0]:
            tails.add(key[1])
        for i in range(len(names)):
            buckets[reveal(key, i, t)].append((key, i))
    assert max(map(len, buckets.values())) <= 2*(1 << (ell-t))
    ready = list(tails)
    fetch = set()
    while ready:
        a = ready.pop()
        for key, i in buckets[a >> (ell-t)]:
            if reveal(key, i, ell) != a:
                continue
            fetch.add(key)
            if key[0] == 0 and key[1] not in tails:
                tails.add(key[1])
                ready.append(key[1])
    assert len(tails) <= width
    fetch.update((0, a) for a in tails)
    local = {key: (tuple(reveal(key, i, ell) for i in range(len(rec[key][0]))),
                   rec[key][1]) for key in fetch}
    assert len(charged) <= 2*m*t + 2*width*(1 << (ell-t))*ell + 6*width*ell
    # Recover only the source trajectory of these fixed test fixtures.
    current = set()
    for _ in range(width+1):
        head = {a for (side, a), r in local.items()
                if not side and model.value(r, lambda j: int(j in current))}
        prior = {a for (side, a), r in local.items()
                 if side and model.value(r, lambda j: int(j in head))}
        if prior != current:
            return current, len(tails), len(charged)
        current = head
    raise AssertionError("fixture path too long")


def test():
    rng = Random(402)
    for k, n in [(1, 4096), (2, 32), (4, 128), (6, 256)]:
        d = model.Layout(k, n)
        order = list(range(n))
        rng.shuffle(order)
        live, long, short = model.complete(d, order)
        perm = list(range(2, d.m+1))
        rng.shuffle(perm)
        rename = [0, 1] + perm
        for index, pairs in enumerate((long, short)):
            rec = scramble(d, pairs, rename)
            flag, data, clock = semantic(d.m, rec, 137)
            assert flag == bool(index)
            assert data == {rename[a] for a in live}
            assert clock == {rename[i] for i in range(1, d.C+1)}
            width = d.C + k*(k+1)//2 + 2
            word, count, cost = printed(d.m, rec, width)
            end = k+1 if index else d.L
            assert word == ({rename[a] for a, t in live.items() if t <= end}
                            | {rename[a] for j, row in d.clock.items() if j <= end for a in row})
            print("k", k, "n", n, "short", flag, "closure", count, "bits", cost)


if __name__ == "__main__":
    test()
