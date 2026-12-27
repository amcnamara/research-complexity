"""Check the hidden-row count with exhaustive erasures and physical queries."""

from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-correction"))
from check import bits, decision, legal, named, observations

def exhaustive():
    # Four physical fronts, two digit bits and one active bit each.
    # Include every active table, even those excluded by the profile.
    complete = []
    for col in range(16):
        for perm in permutations(range(4)):
            word = sum((x + 4*bits(col, x)) << (3*i) for i, x in enumerate(perm))
            complete.append((word, col))
    assert len({w for w, _ in complete}) == 384
    maxima = Counter()
    total = sharp = 0
    for erased in range(1 << 12):
        count = defaultdict(set)
        for w, col in complete:
            count[w & ~erased].add(col)
        holes = erased.bit_count()
        for choices in count.values():
            assert len(choices) <= 1 << holes
            maxima[holes] = max(maxima[holes], len(choices))
            total += 1
            sharp += int(len(choices) == 1 << holes)
        if erased == 0b011011011011:
            # All four singleton tables have the same order-one counts.
            assert any({1, 2, 4, 8} <= choices for choices in count.values())
        if erased == 0b000000001001:
            # Two low digits absent. All four active bits can still be visible.
            assert any({1, 2} <= choices for choices in count.values())
    print("triples, distinct observations, sharp", len(complete)*4096, total, sharp)
    print("max choices per observation by holes", [maxima[h] for h in range(13)])


def recover(fronts, backs, column_pairs, base, pivot, offset, near):
    """Decoder has no row names, matching, sign labels, permutation or table."""
    word = bytearray(base)
    partial = []
    for i in sorted(fronts):
        word[i] = 1
        row = []
        for l, r in column_pairs:
            word[l] = word[r] = 1
            seen = []
            for j in backs:
                word[j] = 1
                for b in (0, 1):
                    word[pivot] = b
                    if near(word):
                        seen.append(offset ^ b)
                word[j] = 0
            word[l] = word[r] = 0
            assert len(seen) <= 1
            row.append(seen[0] if seen else None)
        word[i] = 0
        partial.append(row)
    return partial


def decode(partial, missing, a):
    table = {}
    rest = iter(missing)
    for line in partial:
        row = [next(rest) if bit is None else bit for bit in line]
        x = sum(bit << (a-1-j) for j, bit in enumerate(row[:a]))
        assert x not in table
        table[x] = tuple(row[a:])
    assert next(rest, None) is None
    return tuple(table[x] for x in range(1 << a))


def physical():
    # Here 'near' models any subset of exact acceptances. This stresses
    # the decoder independently of a particular head or stopping rule.
    a, m = 3, 8
    pair = [named(a) + (1 << x, 1 << 6) for x in (0, 1)]
    assert observations(*pair, a, 1)
    c = len(pair[0])
    n, y = 5*m+4*c, 2*(m+c)
    js = list(range(a)) + [a+1, a+2]
    rng = Random(7301)
    layouts = [list(range(n)), list(reversed(range(n))), rng.sample(range(n), n),
               rng.sample(range(n), n)]
    stats = Counter()
    for table, pos in product(pair, layouts):
        legal(table, a)
        goal = tuple(tuple(bits(v, x) for v in table[a+1:]) for x in range(m))
        for alpha, beta, tail in product((0, 1), (0, 1), range(1 << (m-1))):
            fronts = {pos[2*x+alpha] for x in range(m)}
            backs = {pos[n-1-2*x-alpha] for x in range(m)}
            jp = [2*m+2*z+beta for z in js]
            cols = [(pos[j], pos[n-1-j]) for j in jp]
            base = bytearray(n)
            for i in range(m-1):
                base[pos[y+1+i]] = bits(tail, i)
            offset = alpha ^ beta ^ (tail.bit_count() % 2)
            hidden = {(x, z) for x in range(m) for z in js if rng.randrange(4) == 0}
            if tail == 0:
                hidden = set()
            elif tail == 1:
                hidden = set(product(range(m), js))
            elif tail == 2:
                hidden = {(0, a-1), (1, a-1)}
            elif tail == 3:
                hidden = {(0, z) for z in js}

            def near(raw):
                stats["probes"] += 1
                logical = bytes(raw[i] for i in pos)
                if not decision(table, a, logical):
                    return False
                stats["accepted"] += 1
                x = logical.index(1)//2
                z = (logical.index(1, 2*m)-2*m)//2
                return (x, z) not in hidden

            part = recover(fronts, backs, cols, base, pos[y], offset, near)
            extra = []
            for x, line in zip(sorted(range(m), key=lambda u: pos[2*u+alpha]),
                               part, strict=True):
                for z, bit in zip(js, line, strict=True):
                    assert (bit is None) == ((x, z) in hidden)
                    if bit is None:
                        extra.append(bits(table[z], x))
                    else:
                        assert bit == bits(table[z], x)
            assert len(extra) == len(hidden)
            assert decode(part, extra, a) == goal
            stats["slices"] += 1
            stats["holes"] += len(extra)
    print("physical", dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exhaustive()
    physical()
