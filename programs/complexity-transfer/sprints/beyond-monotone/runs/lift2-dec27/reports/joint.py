"""Finite local controls for joint.md. No lower bound relies on enumeration."""
from collections import Counter
from itertools import product

def parity(x):
    return x.bit_count() % 2

def trims(d):
    """Used wires come first. The next f spare wires carry the extra check."""
    count = Counter()
    half = 1 << (d-1)
    for tag, used, allowed, required in [
        ("idle", 0, {0}, {0}),
        ("root", 1, {1}, {1}),
        ("wire", 2, {0, 3}, {0, 3}),
        ("sum", 3, {0, 3, 5, 6}, {0, 3, 5}),
        ("tap", 3, {0, 7}, {0, 7}),
        ("input", 1, {0}, {0}),
    ]:
        # A sum has parent at bit 0. The positive trace never needs 6.
        for f in ([0] if tag == "tap" else range(1, d-used+1)):
            extra = ((1 << f)-1) << used
            low = (1 << used)-1
            row = {a for a in range(2**d) if (a & low) in allowed
                   and not parity(a & extra)}
            assert len(row) >= half//2 and required <= row
            for b in range(1, half//2 + 1):
                base = required | set(sorted(row-required)[:max(0,b-len(required))])
                for enabled in ([False, True] if tag == "input" else [False]):
                    chosen = base | ({1} if enabled else set())
                    assert b <= len(chosen) <= max(3,b+1)
                    assert required <= chosen
                    if tag == "input":
                        assert (1 in chosen) == enabled
                    if tag == "tap":
                        dual = [3, 5, 6]
                    elif tag == "input" and enabled:
                        dual = [extra]
                    elif tag == "idle":
                        dual = [extra]
                    else:
                        dual = [extra, extra | low]
                    for mask in dual:
                        rhs = int(tag == "root" and bool(mask & low))
                        raw = {a for a in range(2**d) if parity(a & mask) == rhs}
                        assert len(raw) == half
                        assert chosen <= raw and len(raw-chosen) <= half-b
                        count[tag] += 1
    return count

def equality_and_guards():
    # All external masks of a three-way equality, including the idle one.
    for a, b, c in product(range(2), repeat=3):
        if (a+b+c) % 2:
            continue
        for u, v in ((a,b), (b,c), (c,a)):
            assert (u, 1-u*v, 1-u*(a+b+c-u-v)) in ((0,1,1),(1,0,1),(1,1,0))
    # Complementing a single bit by a positive threshold on an exact layer.
    tied = 0
    for word in range(1, 1 << 16):
        size = word.bit_count()
        if size > 8:
            continue
        for i in range(16):
            bit = (word >> i) & 1
            assert (size-bit >= size) == (not bit)
            tied += 1
    # Every pattern of empty / smaller / equal / larger relative to p.
    gates = 0
    for rows in product(range(4), repeat=4):
        for value in (0,1):
            # Outside the tie, the simulated predicate can be arbitrary.
            bad = min(rows) >= 2 and (max(rows) > 2 or value)
            accepts = min(rows) > 0 and not bad
            if 0 < min(rows) and max(rows) <= 2 and (min(rows) < 2 or not value):
                assert accepts
            if min(rows) == 0 or (min(rows) >= 2 and (max(rows) > 2 or value)):
                assert not accepts
            gates += 1
    return tied, gates

if __name__ == "__main__":
    for degree in range(4, 9):
        totals = trims(degree)
        print("degree", degree, "row-mask checks", sum(totals.values()), dict(totals))
    print("tied row bits, guard cases", equality_and_guards())
    # Omitting the extra equation can leave a full raw row, too large.
    assert (1 << 4) - 4 > 4
