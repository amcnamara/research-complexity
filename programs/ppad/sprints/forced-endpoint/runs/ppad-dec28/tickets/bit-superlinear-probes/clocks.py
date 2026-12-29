"""Finite structural checks for the permuted clocks and observation bounds."""
from math import comb
from random import Random
from fractions import Fraction
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
PARENT = "cf15e77f64cc51babab082a306d1ecd6664875d9"


def records_module():
    src = (HERE.parent / "bit-binary-uses" / "instances.py").relative_to(ROOT)
    with TemporaryDirectory() as lib:
        file = Path(lib) / "instances.py"
        file.write_bytes(subprocess.check_output(["git", "show", PARENT+":"+str(src)], cwd=ROOT))
        spec = importlib.util.spec_from_file_location("prior_records", file)
        model = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(model)
        return model


model = records_module()


def layout(k, digit_flip):
    """Construct an intact pair of clocks at one reproducible labelling."""
    b = k*k
    L = 2*k+1
    C = L*(L+1)*(L+2)//3
    m = 2*C+2*b
    base = model.Layout(k, 1 << C.bit_length())
    assert base.C == C
    clock = base.clock
    order = Random(12345+k)
    label = {(0, 1): 1}
    used = {1, 2}
    for i in range(k//2, k+1):
        first = 2*b*(i-k//2+1)
        if i % 2 == 0:
            groups = [list(range(first+b*t, first+b*(t+1))) for t in (0, 1)]
        elif digit_flip:
            groups = [[first+j for j in range(2*b) if j.bit_count() % 2 == t]
                      for t in (0, 1)]
        else:
            block = list(range(first, first+2*b))
            order.shuffle(block)
            groups = block[:b], block[b:]
        for t, group in enumerate(groups):
            order.shuffle(group)
            assert len(group) == b and used.isdisjoint(group)
            used.update(group)
            for j, x in enumerate(group, 1):
                label[t, clock[i][j]] = x
    free = (i for i in range(1, m+1) if i not in used)
    for t in (0, 1):
        for a in range(1, C+1):
            if (t, a) not in label:
                label[t, a] = next(free)
    levels = {(t, i): [label[t, a] for a in row]
              for i, row in clock.items() for t in (0, 1)}
    assert len(set(label.values())) == 2*C and 2 not in label.values()
    rows = {}
    for (side, a), (args, tab) in base.public.items():
        if a > C:
            continue
        for t in (0, 1):
            row = tuple(sorted(label[t, x] for x in args)), tab
            if t == 1 and side == 0:
                if a in clock[1]:
                    row = model.ZERO
                if a == clock[2][0]:
                    row = model.row((label[t, clock[1][0]], 2), lambda x, y: x & y)
            rows[side, label[t, a]] = row
    del base
    ell = m.bit_length()
    count = Counter()
    for side in (0, 1):
        for x in range(1, m+1):
            row = rows.get((side, x), model.ZERO)
            names, _ = model.round_trip(row, ell)
            count.update(names)
    assert count[2] == 1 and max(count.values()) == 2
    assert sum(count.values()) == 2*(2*C-3*L-2)+1
    assert 1 == levels[0, k+2][0]
    assert all(rows[0, a] == model.ONE for a in levels[0, 1])
    assert all(rows[0, a] == model.ZERO for a in levels[1, 1])
    assert all(rows[1, a] == model.ZERO for a in levels[0, L]+levels[1, L])
    return m, levels, rows


def check_blocks(k, digit_flip):
    m, levels, rows = layout(k, digit_flip)
    ell, b = m.bit_length(), k*k
    q = b.bit_length()
    changes = set()
    block_rows = 0
    for i in range(k//2, k+1):
        for t in (0, 1):
            for j in range(1, b+1):
                x = levels[t, i][j]
                assert rows[0, x] == model.copy(levels[t, i-1][j])
                assert rows[1, x] == model.copy(levels[t, i+1][j+1])
                block_rows += 2
        if i % 2 == 0:
            continue
        # On the common query the odd P replies reveal exactly the side.
        on = set(levels[0, i+1])
        act = levels[0, i][1:b+1]
        off = levels[1, i][1:b+1]
        assert all(model.value(rows[1, x], on.__contains__) for x in act)
        assert not any(model.value(rows[1, x], on.__contains__) for x in off)
        dest = {rows[0, x][0][0]: x for t in (0, 1) for x in levels[t, i+1][1:b+1]}
        assert dest.keys() == set(act+off)
        assert {dest[x] for x in act} == set(levels[0, i+1][1:b+1])
        if not digit_flip:
            continue
        for a in act:
            for j in range(q):
                c = a ^ (1 << j)
                assert c in dest and dest[c] not in on
                for x, y in [(a, c), (c, a)]:
                    u = dest[x]
                    assert rows[0, u] == model.copy(x)
                    assert model.round_trip(model.copy(y), ell)[0] == (y,)
                    digit = (u-1)*(6+2*ell)+2+(ell-1-j)
                    assert digit not in changes
                    changes.add(digit)
    assert len(changes) == (2*(k//4)*b*q if digit_flip else 0)
    print("k, m, parity layout, block rows, changed digits",
          k, m, digit_flip, block_rows, len(changes))

def link_exhaustive():
    """All core head assignments at a joined link, including both gates."""
    checked = 0
    for p in range(2, 8):
        for a in range(1, p):
            for c in range(1, p):
                for enable in (0, 1):
                    found = set()
                    for h in range(1 << (2*p)):
                        y = [(h >> j) & 1 for j in range(2*p)]
                        x = y[1:p]+y[:1]+y[p+1:]+y[p:p+1]
                        out = x.copy()
                        out[0] &= enable
                        out[p] = 0
                        out[a], out[p+c] = x[p+c], x[a]
                        if y == out:
                            found.add(h)
                        checked += 1
                    assert found == {0}
    print("joined head assignments", checked)


def masks(q):
    Q = 1 << q
    M = (4*Q*Q+3*(Q-1)-1)//(3*(Q-1))
    assert M <= 2*Q and 3*(Q-2)*M <= 4*Q*Q <= 3*(Q-1)*M
    for delta in range(1, Q):
        # One representative per difference of the two offsets.
        separated = sum((delta & h).bit_count() % 2 for h in range(Q))
        assert 2*separated == Q
        assert Fraction((Q-separated-1)*M, 2*Q*Q) <= Fraction(1, 3)
    assert Fraction((Q-1)*M, 2*Q*Q) >= Fraction(2, 3)
    print("mask bits, red tie numerator, denominator", q, M, 2*Q)


def single_observation(k):
    Q, d = 2*k*k, k//4
    best = max(Fraction(n*(Q-n), comb(Q, 2)) for n in range(Q+1))
    assert best == Fraction(Q, 2*(Q-1))
    assert best+Fraction(1, d) < Fraction(2, 3)
    print("k, upper bound on one-observation full success", k, best+Fraction(1, d))


if __name__ == "__main__":
    link_exhaustive()
    for q in range(3, 12):
        masks(q)
    for scale in (32, 64, 128):
        single_observation(scale)
    for scale in (8, 16, 32):
        check_blocks(scale, True)
        check_blocks(scale, False)
