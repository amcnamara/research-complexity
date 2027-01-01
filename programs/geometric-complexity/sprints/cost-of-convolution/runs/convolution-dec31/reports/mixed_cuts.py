"""Replay supporting lemmas and exact small examples for the mixed cut test."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'GOAL.md').is_file())
SOURCE = ('e3d4680005456b29e9ae5a303443d2be76fe344a:'
          'programs/geometric-complexity/sprints/recovering-unique-disjointness/'
          'runs/udisj-dec31/tickets/ud-pair/Crossing.lean')


def lean():
    command = [str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0',
               '-DwarningAsError=true']
    with TemporaryDirectory(dir=HERE) as tmp:
        source = Path(tmp)/'Crossing.lean'
        source.write_bytes(subprocess.check_output(['git', 'show', SOURCE], cwd=ROOT))
        paths = [tmp] + [str(p) for p in (ROOT.parent/'math/.lake/packages').glob('*/.lake/build/lib/lean')]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        subprocess.run(command + ['--root='+tmp, '-o', str(source.with_suffix('.olean')), str(source)],
                       env=env, cwd=ROOT/'lean', check=True)
        subprocess.run(command + [str(HERE/'MixedCuts.lean')], env=env,
                       cwd=ROOT/'lean', check=True)


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for j, p in enumerate(row):
            if not p:
                continue
            if j in pivots:
                row = [a-p*b for a, b in zip(row, pivots[j], strict=True)]
            else:
                pivots[j] = [a/p for a in row]
                break
    return len(pivots)


def moments():
    words = singles = pairs = 0

    def g(i):
        return (i-1)*(i-2)//2

    for t in range(1, 9):
        rows = []
        for y in product((0, 1), repeat=t):
            words += 1
            row = []
            for bit in y:
                row.append(g(bit)-g(0))
                assert row[-1] == -bit
                singles += 1
            for a,b in combinations(y, 2):
                row.append(g(a+b)-g(a)-g(b)+g(0))
                assert row[-1] == a*b
                pairs += 1
            if sum(y) <= 2:
                rows.append(row)
        assert rank(rows) == t*(t+1)//2
    print('words, single and pair contrasts', words, singles, pairs)


def contacts():
    # Two positive slots for each column, with a tie and nonlinear
    # individual row coefficients. Their totals have affine difference.
    checks = 0

    def row(t):
        left, right = max(0, 1-2*t), max(0, 2*t-1)
        return (t*left, (1-t)*left, (1-t*t)*right, t*t*right)

    def read(t,v):
        return sum(a*b for a,b in zip(row(t),v,strict=True))

    x, y = (1,1,0,0), (0,0,1,1)
    diff = tuple(a-b for a,b in zip(x,y,strict=True))
    for i in range(1, 20):
        t = Fraction(i,20)
        assert read(t,diff) == 1-2*t
        if i == 10:
            assert row(t) == (0,)*4 and read(0,diff) != 0
            continue
        z = y if i < 10 else x
        for endpoint in (0,1):
            near = (100*t + endpoint)/101
            assert read(t,z) == read(near,z) == 0
            if (endpoint == 1) == (i < 10):
                assert read(endpoint,z) == 1
            for a,b in product(range(-2,3),repeat=2):
                v = ((0,0,a,b) if i < 10 else (a,b,0,0))
                assert read(t,v) == read(near,v) == 0
                # Pointwise vanishing alone does not give extrapolation.
                if a or b:
                    assert any(read(Fraction(j,10),v) for j in (1,2,8,9))
                checks += 1
    print('generic contact checks and separate tie', checks)


def masks():
    # One set of linear equations defines L. Test all coordinate masks
    # and unordered bipartitions. Projecting to coordinates rather than
    # restricting to supported moves would give a different dimension.
    columns = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,1,1)]
    U = (1 << len(columns))-1
    dims = []
    for i in range(U+1):
        group = [v for j,v in enumerate(columns) if i >> j & 1]
        dims.append(len(group)-rank(group))
    count = equal = strict = 0
    for subset in range(1,U//2+1):
        def cut(i):
            return dims[i]-dims[i & subset]-dims[i & (U ^ subset)]
        for keep in range(U+1):
            assert 0 <= cut(keep) <= cut(U)
            equal += int(cut(keep) == cut(U) > 0)
            strict += int(0 < cut(keep) < cut(U))
            count += 1
    assert equal and strict
    print('masks times cuts, positive equality, positive strict', count, equal, strict)


def constants():
    # Check all three floors at representative scales.
    cases = 0
    for power in range(55, 261):
        for k in (3*(2**power//3), 3*(2**power//3+1)):
            t = k//2**52
            h = k*(k-1)//2 - k*k//8
            assert h//(4*k) >= 2**40*(t + k//2**52)
            u = 3*(t//3)
            p = t*(t+1)//2
            assert p - u*(u-1)//2 <= 3*t
            for s in (1, 2, 17, power, 1 << (power-55)):
                assert 3*t+4*u*2**40*(s+1) <= t*(3+2**42*(s+1))
                cases += 1
    print('floor checks',cases)


if __name__ == '__main__':
    moments()
    contacts()
    masks()
    constants()
    if '--lean' in sys.argv:
        lean()
