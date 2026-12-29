"""Rebuild both fixed placements from the pinned, local tile routine."""
from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import subprocess
import sys

BASE = '512cf6464b11d551b89686f89594a1c22906779e'
HERE = Path(__file__).resolve().parent
PREV = HERE.parent / 'bit-face-reads'
ROOT = HERE.parents[7]
assert (ROOT / 'GOAL.md').exists()
name = (PREV / 'tiles.py').relative_to(ROOT)
assert (ROOT / name).read_bytes() == subprocess.check_output(
    ['git', 'show', BASE + ':' + str(name)], cwd=ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(PREV))
from tiles import B, R, T, L, hits, tile  # noqa: E402

# Sites relative to (A+16*T,16*T), including the base strip offset in y.
SITES = {
    False: ((15, 8, 1), (23, 17, 0)),
    True: ((7, 6, 0), (23, 22, 0)),
}


@cache
def field(center, mode):
    """One isolated pair. 0 empty, 1 one-way, 2 two-cycle, 3 origin."""
    ports = defaultdict(lambda: [0]*4)
    if mode == 3:
        ports[0, 0][B] = 1
    for a, b in [(0, 1), (1, 0)][:1 if mode == 3 else mode]:
        h, v = ((R, B) if a < b else (L, T))
        ports[a, a][h] = -1
        ports[b, a][(h+2) % 4] = 1
        ports[b, a][(v+2) % 4] = -1
        ports[b, b][v] = 1
    board = {}
    found = []
    for i, j in product(range(2), repeat=2):
        d = tile(tuple(ports[i, j]), center)
        for (u, v), lab in d.items():
            assert board.setdefault((16*i+u, 1+16*j+v), lab) == lab
        found += [(16*i+x, 1+16*j+y, o, s) for x, y, o, s in hits(d)]
    a, b = SITES[center]
    expect = [(*a, -1), (*b, 1)] if mode == 1 else ([(*b, 1)] if mode == 3 else [])
    assert found == expect
    return {p: c for p, c in board.items() if c}


def vertices(site):
    x, y, o = site
    return [(x+o, y+o), (x+1-o, y+o), (x+o, y+1-o)]


def norm(p, q):
    return max(abs(p[0]-q[0]), abs(p[1]-q[1]))


def radius(p, site, near=False):
    return min(norm(p, q) for q in vertices(site)) if near else norm(p, site)


def contour(d, site, t):
    x, y, _ = site
    path = [(x+i, y-t) for i in range(-t, t)] + [(x+t, y+i) for i in range(-t, t)]
    path += [(x-i, y+t) for i in range(-t, t)] + [(x-t, y-i) for i in range(-t, t)]
    codes = [d.get(p, 0) for p in path]
    return sum((a, b) == (1, 2) for a, b in zip(codes, codes[1:]+codes[:1])) - sum(
        (a, b) == (2, 1) for a, b in zip(codes, codes[1:]+codes[:1]))


def tables(center):
    a, b = field(center, 1), field(center, 2)
    return sorted(a), sorted(p for p in a.keys() | b.keys() if a.get(p) != b.get(p))


def lean_data():
    for center, tag in enumerate(['rim', 'mid']):
        for points, kind in zip(tables(bool(center)), ['Yes', 'Diff']):
            yield 'def ' + tag + kind + ' : List Point := [' + ', '.join(
                f'({x},{y})' for x, y in points) + ']'


def ranges():
    for center, sites in SITES.items():
        for mode in range(4):
            field(center, mode)
        yes, diff = tables(center)
        for typ, site in enumerate(sites):
            shell = []
            for near in [False, True]:
                limits = []
                for points in [yes, diff]:
                    rs = {radius(p, site, near) for p in points if p not in vertices(site)}
                    assert rs == set(range(min(rs), max(rs)+1))
                    limits.append((min(rs), max(rs)))
                assert limits[1][0] <= limits[0][0] and limits[1][1] >= limits[0][1]
                shell.append(limits)
            wind = [(t, contour(field(center, 1), site, t)) for t in range(2, 36)]
            assert all(contour(field(center, 2), site, t) == 0 for t in range(2, 36))
            last = (16-typ if center else 9-typ)
            assert wind == [(t, (2*typ-1) if t <= last else 0) for t in range(2, 36)]
            print('center', center, 'site', site, 'shells [yes,diff]', shell, 'last winding', last)


if __name__ == '__main__':
    ranges()
    code = (HERE / 'Rings.lean').read_text().splitlines()
    assert [line for line in code if ' : List Point :=' in line] == list(lean_data())
    print('all four Lean point lists match the pinned fillings')
