"""Synthetic tests of the timer, blocked transfers and grouped OR sharing."""
from itertools import product
from traces import p, E, ROWS, SEVEN
from face_replay import (MASK, RAW, TOKEN, INDEX, LEGAL, UNIONS, AUX, OUT,
                         startup, step, extract, I, J, V, F, NAME)
from faces import bank


def timer(masks, r, old=None):
    if old is None:
        return {U: int(len(A)+r <= len(masks)+1) for U, A in bank(masks).items()}
    bits = {}
    for U, A in bank(masks).items():
        if len(A) == 1:
            bits[U] = 1
            continue
        choices = {old[frozenset().union(*(A-{H}))] for H in A}
        assert len(choices) == 1
        bits[U], = choices
    return bits


def verify_age():
    steps = 0
    for w in range(2, 8):
        m = 2**w
        full = frozenset(range(1, m))
        masks = [frozenset(i for i in full if i & (1 << j)) for j in range(w)]
        cells = bank(masks)
        assert len(cells) == m-1
        for r in range(1, w+1):
            bits = None
            for age in range(1, r+1):
                bits = timer(masks, r, bits)
                assert bits == {U: int(len(A)+r <= w+age) for U, A in cells.items()}
                assert bits[full] == int(age == r)
                steps += 1
    print(f"w=2..7, all delays and deletions, {steps} timer ages")


def walk(data, stale, r, omit=None):
    # After the full frame test only, on the parent replay's real addresses.
    col = startup(data, stale)
    for j in MASK:
        col, _ = step(col, RAW[j], 0)
    for _ in MASK:
        col, _ = step(col, RAW[TOKEN[0]], 0)
    assert col["union", INDEX]
    masks = UNIONS[INDEX]
    marks = set()
    gates = 0
    for i in I:
        for age in range(1, r+1):
            accept = col["union", INDEX]
            assert accept == (age == 1)
            # Attempt a noncolour mark even when the timer is not ready.
            token = (0 if i == omit else i) if accept else 1
            c, _ = step(col, RAW[TOKEN[token]], 1)
            if accept:
                timers = timer(masks, r)
                if token:
                    marks.add(token)
            else:
                timers = timer(masks, r, {U: col["union", U] for U in UNIONS})
                for j in V:
                    c["pending", j] = col["pending", j]
            for U, value in timers.items():
                c["union", U] = value
            assert all(c[x] == col[x] for x in J if x[1] not in UNIONS)
            assert {j for j in I if c["pending", j]} == marks
            assert c["union", INDEX] == (age == r)
            gates += 1
            col = c
    assert gates == r*len(I)
    assert col["union", INDEX]
    hit = set()
    for age in range(1, p.W+3):
        col, now = step(col, RAW[TOKEN[0]], 0)
        hit |= now
        for x in AUX:
            _, h, f = x
            U = frozenset(i for i, _ in f)
            assert col[x] == (LEGAL[U][0] < age and U <= marks and
                              all(data[i, h] == v for i, v in f))
        if age <= p.W+1 or omit is not None:
            assert not (now & OUT)
    return hit


def check_marking():
    assert E.isdisjoint(ROWS.values())
    for r in (1, 2):
        hits = set()
        for j, x in enumerate(sorted(OUT, key=ROWS.get)):
            seen = walk(extract(ROWS[x]), j % 2, r)
            assert seen & OUT == {x}
            hits |= seen
        for j, f in enumerate(product(V, repeat=len(I))):
            data = {(i, h): f[i-1] if h in NAME else f[i-1] % 2 for i in V for h in F}
            hits |= walk(data, j % 2, r)
        assert AUX | OUT <= hits
        for i in I:
            walk(extract(ROWS["query", 0]), 1, r, omit=i)
        print(f"m=4, delay {r}, {len(AUX)} eligible match rows, "
              f"{len(OUT)} outside targets, all {len(I)} mark omissions")


def grouped():
    # Every group belongs to at most one name bank. Compare its merged OR
    # to the unique noncolour name on each of the two printed templates.
    banks = {}
    for side, offset, digit in product((0, 1), (0, 1), range(p.W)):
        k = (side, offset, digit)
        banks[k] = [len(p.HEADER)+(side*p.M+i)*p.BITS+2+offset*p.W+digit for i in I]
    owner = {j: key for key, seq in banks.items() for j in seq}
    assert len(owner) == sum(map(len, banks.values()))
    words = sorted(E | set(SEVEN) | set(ROWS.values()))
    for size in (0, 1, 2, 6):
        batch = words[::101][:size]
        assert len(batch) == size
        groups = {}
        for j in range(p.N):
            pattern = "".join(x[j] for x in batch)
            groups.setdefault((owner.get(j), pattern), []).append(j)
        assert len(groups) <= (4*p.W+1)*2**size
        for x in words:
            nz = {k: any(x[j] == "1" for j in seq) for k, seq in groups.items()}
            ones = {k: all(x[j] == "1" for j in seq) for k, seq in groups.items()}
            for n, y in enumerate(batch):
                assert (x == y) == all(ones[k] if k[1][n] == "1" else not nz[k]
                                       for k in groups)
            if x in E:
                rows = p.read(x)
                for key in banks:
                    side, slot, digit = key
                    names = [args for args, _ in rows[side*p.M+1:(side+1)*p.M] if args]
                    assert len(names) <= 1
                    value = 0 if not names or slot >= len(names[0]) else names[0][slot]
                    assert any(nz[k] for k in groups if k[0] == key) == bool(
                        int(p.bits(value, p.W)[digit]))
    print(f"{len(words)} printed words, 4 batch sizes, {len(banks)} name banks")


if __name__ == "__main__":
    verify_age()
    check_marking()
    grouped()
