"""Check a permutation of the red subsequence with the parent unit-step traces.

A bit mask and a length represent a finite word, slot zero at the low end.
Integer operations used to test verdicts are reference operations. The
movement proof charges physical scans, counters and one-head block lookup.
"""

from itertools import groupby, product
from pathlib import Path
from random import Random
from runpy import run_path

from words import a, m, c, rows, answer

parent = Path(__file__).resolve().parents[1] / "sb-concentrated" / "traces.py"
PathHead = run_path(str(parent))["PathHead"]
q = 16
N = 5*m+4*c
R = (1 << (4*m))-1
C = (1 << (4*c))-1
Y = 4*m+4*c


class ZeroPath(PathHead):
    """Use the same finite blank transitions, with eight-digit tape marks."""
    def __init__(self, mixed):
        self.mixed = mixed
        self.phase = self.moves = self.pos = 0
        self.tape = {0: "H", -m: "L", m: "R"}
        for phase in ([0, 2] if mixed else [0]):
            self.tape[a if mixed else a+2, phase] = 2


def layout(rng, shuffled):
    # Token 4*x + 2*sign + copy. The old order can start with one
    # arbitrary slot per address, cycling through every digit block.
    old = []
    if shuffled:
        for i in range(m):
            hi, lo = i % q, i//q
            old.append(4*(q*hi + (lo ^ hi)) + rng.randrange(4))
        rest = sorted(set(range(4*m))-set(old))
        rng.shuffle(rest)
        old.extend(rest)
    else:
        for s in range(2):
            for i in range(m):
                hi, lo = i % q, i//q
                x = q*hi + (lo ^ hi ^ (s*(q-1)))
                old.extend([4*x+2*s, 4*x+2*s+1])
    assert sorted(old) == list(range(4*m))
    first = [v//4 for j, v in enumerate(old) if old.index(v ^ 1) > j]
    assert all(len({x//q for x in first[j:j+q]}) == q for j in range(0, m, q))
    cols = list(range(4*c))
    rng.shuffle(cols)
    return old, cols


def prepare(old, A, B, H, mixed):
    changed = [u != v for u, v in zip(A, B)]
    red = [changed[token//4] for token in old]
    names = iter(i for i in range(4*m) if changed[i//4])
    new = [next(names) if r else u for r, u in zip(red, old)]
    assert sorted(new) == list(range(4*m))
    blue_early = [not red[j] and old.index(tok ^ 1) > j for j, tok in enumerate(old)]
    stop = max((j for j, e in enumerate(blue_early) if e), default=-1)
    h, x, states = ZeroPath(mixed), 0, []
    for j in range(4*m):
        if red[j]:
            x = new[j]//4
        states.append((j, h.moves, x, h.translated() if j <= stop else None))
        if j < stop:
            h.zero()

    active = [i for i, r in enumerate(red) if r]
    code = {}
    skipped = split = copies = max_blocks = 0
    previous = -1
    for k, g in groupby(states, key=lambda item: sum(item[:3])//H):
        skipped += k-previous-1
        previous = k
        copies += 1
        group = list(g)
        p, t, low, snap = group[0]
        end = group[-1][0]+1
        e = sum(red[:p])
        addresses = [new[j]//4 for j in range(p, end) if red[j]]
        records = []
        if addresses:
            start = q*(addresses[0]//q)
            limit = q*(1+addresses[-1]//q)
            count = (limit-start)//q
            max_blocks = max(max_blocks, count)
            assert count <= 2 + H//q
            f = sum(changed[:start])
            records = [x for x in range(start, limit) if changed[x]]
            split += e % 4 != 0
        for j, steps, hi, real in group:
            assert j-p+steps-t+hi-low < H
            if blue_early[j]:
                h = snap.translated()
                for _ in range(j-p):
                    h.zero()
                assert h.same_configuration(real) and h.moves == steps-t
                code[j] = None  # matched blue restart
            if red[j] and new[j] % 2 == 0:
                u = e + sum(red[p:j])
                row = records[u//4-f]
                assert new[j] == 4*row + u % 4
                code[j] = (row, (u//2) % 2, (1 << j) | (1 << active[u+1]))
    print("changed, mixed, H, groups, skipped, partial starts, max blocks",
          sum(changed), mixed, H, copies, skipped, split, max_blocks)
    assert copies <= 1 + (5*m+states[-1][1])//H
    return new, code


def pairs(order):
    return [(1 << order.index(2*r)) | (1 << order.index(2*r+1))
            for r in range(len(order)//2)]


def verify(A, B, old, cols, new, code, rng):
    rr, cc = pairs(new), pairs(cols)
    orig = {u: i for i, u in enumerate(pairs(old))}
    column = {u: i for i, u in enumerate(cc)}

    def transfer(word, length):
        if length != N:  # exact source on blue, strip and marker on red
            return False
        rb = word & R
        j = (rb & -rb).bit_length()-1
        if j not in code:
            return False
        pair = (word >> (4*m)) & C
        z = column.get(pair)
        if z is None:
            return False
        if code[j] is None:
            # Reference verdict of the original source after replay.
            if rb not in orig:
                return False
            idx = orig[rb]
            x, sign, T = idx//2, idx % 2, A
        else:
            x, sign, expected = code[j]
            if rb != expected:
                return False
            T = B
        return (answer(T, x, z//2) ^ sign ^ z ^ (word >> Y).bit_count()) % 2 == 0

    yes = no = errors = 0
    for r, z in product(range(2*m), range(2*c)):
        payload = rng.getrandbits(m-1)
        parity = (answer(B, r//2, z//2) ^ r ^ z) & 1
        payload |= ((payload.bit_count() ^ parity) & 1) << (m-1)
        word = rr[r] | cc[z] << (4*m) | payload << Y
        assert transfer(word, N)
        yes += 1
        assert not transfer(word ^ (1 << Y), N)
        no += 1
    # Every wrong pair of row slots, including old pairs of moved rows.
    for i in range(4*m):
        for j in range(i+1, 4*m):
            if new[i] ^ new[j] != 1:
                word = (1 << i) | (1 << j) | (cc[0] << (4*m))
                assert not transfer(word, N) and not transfer(word | (1 << Y), N)
                errors += 2
    for r in [0, 1, m, m+1, 2*m-1]:
        word = rr[r] | (cc[-1] << (4*m))
        if not transfer(word, N):
            word |= 1 << Y
        assert transfer(word, N)
        for j in range(Y):
            assert not transfer(word ^ (1 << j), N)
            errors += 1
        for j in range(N):
            assert not transfer(word % (1 << j), j)
            assert not transfer(word, N+1+j)
            errors += 2
    print("positives, parity errors, other faults", yes, no, errors)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = Random(9532)
    for shuffled in (False, True):
        old, cols = layout(rng, shuffled)
        print("shuffled, first 16 earlier slots touch 16 distinct blocks", shuffled)
        for width in (8, 22):
            A, B = rows(0, width), rows(1, width)
            new, code = prepare(old, A, B, 37, shuffled)
            verify(A, B, old, cols, new, code, rng)
        # Boundary runs for the movement interface, with no spectral claim.
        for T in (A, tuple(z ^ 1 for z in A)):
            prepare(old, A, T, 1, shuffled)
        prepare(old, A, B, 32*m, shuffled)
