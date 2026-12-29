"""Radius-nine comparison table, including the truncated bottom edge."""
from ast import literal_eval
from itertools import product
from pathlib import Path
from runpy import run_path
import subprocess
import sys

BASE = 'bc0d2b9b7b74a50442873a4890338c38ac7cb78e'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
OLD = HERE.parent / 'bit-partial-shell'
ORIGINAL = OLD.parent/'bit-simplex'/'tiles.py'
for path in [OLD/'views.py', OLD.parent/'bit-face-reads'/'tiles.py', ORIGINAL]:
    assert path.read_bytes() == subprocess.check_output(
        ['git', 'show', BASE+':'+str(path.relative_to(ROOT))], cwd=ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(OLD))
from views import SITES, code, minimal, numbered, ports, ring, sets, windows  # noqa: E402

RING = ring(9)
base_tile = run_path(str(ORIGINAL))['tile']


def differences(k):
    yes, no = sets(9, k)
    bad = set(no)
    for sign in (-1, 1):
        pos, neg = sets(9, k, sign)
        assert not pos
        bad.update(neg)
    return {x ^ y for x in yes for y in bad}


ROWS = minimal(word for k in range(4) for word in differences(k))
PAIRS = ROWS[:16]
assert len(ROWS) == 26 and all(z.bit_count() == 2 for z in PAIRS)
assert sum(PAIRS).bit_count() == 32
assert not any(a & b for i, a in enumerate(PAIRS) for b in PAIRS[:i])


def contains(row):
    return any(row & a == a for a in ROWS)


def outside(k):
    # An out-of-board vertex has both bits one.
    height = (1+SITES[k][1]) % 16
    return sum(3 << (2*r) for r, (_, y) in enumerate(RING) if height+y < 0)


def exterior(k):
    # R and L with Y=8 and horizontal tile >= 4.
    # No row below the source and no column from a negative row.
    assert k in (1, 3)
    out = set()
    for rows, cols in windows(1):
        if rows[0] is not None or -2 in cols:
            continue
        val = code(ports((rows, cols), 1), k, 9)
        for r, (_, y) in enumerate(RING):
            if y <= -8:
                val &= ~(3 << (2*r))
                val |= (2 if y == -8 else 3) << (2*r)
        out.add(val)
    assert len(out) == 4
    return out


def first_row(k, i, end):
    # At Y=8 all on-array probes are in the CLOSED bottom tile row.
    # It sees only the route from 0 to end, even at the top seam.
    a, b, _ = SITES[k]
    assert b == 7 and end > 0
    def at(dx, dy):
        col, u = divmod(a+dx, 16)
        h, y = i+col, b+dy
        if y < -1:
            return 3
        if y == -1:
            return 1 if 16*h+u <= 7 else 2
        assert 0 <= y <= 16
        if h == 0:
            ports0 = (1, -1, 0, 0)
        elif 0 < h < end:
            ports0 = (0, -1, 0, 1)
        elif h == end:
            ports0 = (0, 0, -1, 1)
        else:
            ports0 = (0, 0, 0, 0)
        return base_tile(ports0)[u, y]
    return sum(at(x, y) << (2*r) for r, (x, y) in enumerate(RING))


def verify():
    for k in range(4):
        pos, _ = sets(9, k)
        diffs = differences(k)
        assert all(map(contains, diffs))
        lost = [x for x in pos if not contains(~x & outside(k))]
        if k in (1, 3):
            near = {first_row(k, 0, end) for end in (1, 2)}
            assert len(near) == (2 if k == 1 else 1)
            far = {first_row(k, 4, end) for end in range(2, 7)}
            assert far == exterior(k)
            bottom = {x ^ y for x in pos for y in near | far}
            assert len(lost) == 3 and all(map(contains, bottom))
            print('BRTL'[k], 'bottom words at source', len(near), 'elsewhere', len(far))
        else:
            assert not lost
        print('BRTL'[k], 'yes', len(pos), 'distinct differences', len(diffs),
              'unresolved by outside markers alone', len(lost))


def bits(mask):
    return sum(1 << i for i in mask)


def sites(mask):
    return {i//2 for i in numbered(mask)}


def counts():
    # Any 16-bit solution takes exactly one member of each disjoint pair.
    sols = []
    for choice in product(*(numbered(z) for z in PAIRS)):
        take = bits(choice)
        if all(z & take for z in ROWS[16:]):
            sols.append(choice)
    assert len(sols) == 1568
    print('minimum bits', len(sols[0]), 'choices', len(sols), 'example', sols[0])
    # Project each row to positions. Exactly two disjoint three-vertex paths
    # and twelve independent pairs remain after dropping redundant supersets.
    edges = minimal(bits(sites(z)) for z in ROWS)
    assert edges == tuple(sorted(bits(sites(z)) for z in PAIRS))
    assert [numbered(a & b) for i, a in enumerate(edges) for b in edges[:i] if a & b] == [[19], [53]]
    print('minimum sites', 14, 'choices', 2**12)


if __name__ == '__main__':
    verify()
    counts()
    src = (HERE/'Cover.lean').read_text()
    body = src.split(':= #', 1)[1].split('def row', 1)[0].strip()
    assert literal_eval(body) == [numbered(x) for x in ROWS]
    chosen = literal_eval(src.split('def chosen : Finset Nat := ', 1)[1].split('.toFinset', 1)[0])
    assert len(chosen) == 16 and all(z & bits(chosen) for z in ROWS)
    print('26 Lean rows and chosen positions agree')
