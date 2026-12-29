"""Finite author checks for the two-bank bound. Standard library only."""
from itertools import product
from math import isqrt
from random import Random


def members(mask):
    while mask:
        one = mask & -mask
        yield one.bit_length() - 1
        mask ^= one


ALL = (1 << 16) - 1
ROW = [15 << (4*i) for i in range(4)]
COL = [0x1111 << i for i in range(4)]
NEIGHBORS = [ALL ^ (ROW[i//4] | COL[i%4]) for i in range(16)]


def projections(mask):
    return tuple([i for i, stripe in enumerate(axis) if stripe & mask]
                 for axis in (ROW, COL))


def edge(mask):
    for i in members(mask):
        if mask & NEIGHBORS[i]:
            return i, next(members(mask & NEIGHBORS[i]))
    raise AssertionError("no starting edge")


def tree(mask, root):
    marked = 1 << root
    arcs = []
    for _ in range(15):
        for i in members(marked):
            nb = NEIGHBORS[i] & (mask ^ marked)
            if nb:
                j = next(members(nb))
                arcs.append((i, j))
                marked |= 1 << j
                break
        else:
            break
    return arcs, marked


def compare(cell, parent):
    return (int(cell//4 != parent//4), int(cell%4 != parent%4))


def check_masks():
    wide = alone = total = 0
    for mask in range(1, ALL + 1):
        if min(map(len, projections(mask))) <= 2:
            continue
        wide += 1
        act = sum(1 << i for i in members(mask) if NEIGHBORS[i] & mask)
        assert (mask ^ act).bit_count() <= 1
        alone += int(mask != act)
        p, q = edge(mask)
        for root in (p, q):
            arcs, marked = tree(mask, root)
            assert len(arcs) <= 15 and marked == act
            total += len(arcs)
            for parent, child in arcs:
                assert compare(parent, parent) == (0, 0)
                assert compare(child, parent) == (1, 1)
                assert parent != child
    print("Nonempty masks, wide masks, wide with isolate, tree arcs",
          ALL, wide, alone, total)


def block(x, u, v, choose):
    replies = []
    for i, value in enumerate(x):
        third = next((y for z, y in zip(x, replies) if z != y), value)
        replies.append(choose((third, u, v), i))
    assert tuple(replies) == x or replies[-1] in (u, v)
    return tuple(replies)


def check_blocks():
    count = 0
    for width in range(1, 8):
        for x in product((0, 1), repeat=width):
            for u, v in product((0, 1), repeat=2):
                for choice in product((0, 1), repeat=width):
                    block(x, u, v, lambda bits, j: choice[j] if choice[j] in bits else bits[0])
                    count += 1
    print("Bit-block cases with all possible replies", count)


def checks_at_depth(rng, n, clock, policy):
    a = n - int(clock)
    L = n*n
    d = a - (L.bit_length()-1)
    D = d + 1
    assert 1 <= d and D <= a
    t = isqrt(D-1)+1
    calls = failed = 0
    words = [tuple(rng.randrange(2) for _ in range(a)) for _ in range(3)]
    b, c = (2*w[0] + w[1] for w in words[1:])
    actual = 4*b + c
    mask, known = ALL, ()

    def choose(bits, _):
        nonlocal calls
        calls += 1
        return bits[policy] if policy < 3 else rng.choice(bits)

    while min(map(len, projections(mask))) > 2 and len(known) < D:
        p, q = edge(mask)
        x = words[0][len(known):min(D, len(known)+t)]
        y = block(x, *compare(actual, p), choose)
        root = p if y[-1] else q
        assert actual != root or y == x
        arcs, marked = tree(mask, root)
        for parent, child in arcs:
            assert actual != parent or x == y
            if choose((int(x != y), *compare(actual, parent)), 0):
                assert actual != parent
                mask ^= 1 << parent
                failed += 1
                break
            assert actual != child or x == y
        else:
            assert not (marked >> actual) & 1 or x == y
            known += y
        assert mask >> actual & 1
        if NEIGHBORS[actual] & mask:
            assert known == words[0][:len(known)]

    assert calls <= ((D+t-1)//t + 16)*(t+15) and failed <= 16
    row, col = projections(mask)
    if min(len(row), len(col)) <= 2:
        bank = 1 if len(row) <= 2 else 2
        prefixes = row if bank == 1 else col
        hit_a = False
    else:
        iso = [i for i in members(mask) if not NEIGHBORS[i] & mask]
        assert len(known) == D and len(iso) <= 1
        bank, prefixes = 1, [i//4 for i in iso]
        hit_a = words[0][:D] == known
    paid = words[bank][2:D]
    assert len(paid) == d-1
    assert hit_a or words[bank][:D] in {
        (r//2, r%2) + paid for r in prefixes
    }
    slots = len(prefixes) + int(min(len(row), len(col)) > 2)
    assert slots * (1 << (a-D)) <= L
    return bank, failed


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_masks()
    check_blocks()
    rng = Random(13)
    cases = [checks_at_depth(rng, n, clock, policy)
             for n in (8, 16, 32, 64, 128) for clock in (False, True)
             for policy in range(4) for _ in range(128)]
    assert {role for role, _ in cases} == {1, 2}
    print("Sampled histories, maximum restarts", len(cases), max(k for _, k in cases))
