"""Exact finite comparison of projected labels in a three by three window."""
from functools import cache
from itertools import product
from pathlib import Path
import subprocess
import sys

BASE = '1b692fc0d399da093e67762aa7c2e760bf65702c'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
SUPPORT = HERE.parent / 'bit-face-reads'
name = SUPPORT / 'tiles.py'
assert name.read_bytes() == subprocess.check_output(
    ['git', 'show', BASE + ':' + str(name.relative_to(ROOT))], cwd=ROOT)
sys.path.insert(0, str(SUPPORT))
sys.dont_write_bytecode = True
from tiles import tile  # noqa: E402

SITES = [(7, 0, 0), (15, 7, 1), (7, 15, 1), (0, 7, 0)]
LINE = (-1, 0, 1)


def windows(direction=0):
    # Local row and column indices -1..1. On a remote side retain just
    # whether an unmatched route goes through the window or avoids it.
    remote = (-2, None, 2) if not direction else (None, 2*direction)
    for rows in product(LINE+remote, repeat=3):
        used = {i: j for j, i in zip(LINE, rows) if i in LINE}
        if len(used) < sum(i in LINE for i in rows):
            continue
        if not direction and any(i == j for i, j in zip(LINE, rows)):
            continue
        cols = [(used[i],) if i in used else tuple(-r if r else None for r in remote)
                for i in LINE]
        for pre in product(*cols):
            yield rows, pre


def c(u, v, k):
    return int(u <= k < v)-int(v <= k < u)


@cache
def ports(win, direction):
    rows, cols = win
    result = {}
    for i, j in product(LINE, repeat=2):
        start = j-5*direction
        end = i+5*direction
        d, p = rows[j+1], cols[i+1]
        if d is None:
            d = start
        if p is None:
            p = end
        result[i, j] = (c(p, end, j-1), -c(start, d, i), -c(p, end, j), c(start, d, i-1))
    return result


@cache
def ring(t):
    return ([(i, -t) for i in range(-t, t)] + [(t, i) for i in range(-t, t)]
            + [(i, t) for i in range(t, -t, -1)] + [(-t, i) for i in range(t, -t, -1)])


@cache
def pieces(k, t):
    a, b, _ = SITES[k]
    slots = {}
    for r, (x, y) in enumerate(ring(t)):
        i, u = divmod(a+x, 16)
        j, v = divmod(b+y, 16)
        slots.setdefault((i, j), []).append((u, v, 2*r))
    return {p: tuple(group) for p, group in slots.items()}


@cache
def strip(word, group):
    table = tile(word, False)
    return sum(table[x, y] << r for x, y, r in group)


def code(w, k, t):
    return sum(strip(w[p], group) for p, group in pieces(k, t).items())


def labels(t, mask):
    return [(x, y, b+1) for r,(x, y) in enumerate(ring(t)) for b in range(2)
            if mask >> (2*r+b) & 1]


def minimal(rows):
    out = []
    for x in sorted(set(rows), key=lambda x: (x.bit_count(), x)):
        if not any(x & y == y for y in out):
            out.append(x)
    return tuple(out)


def arcs(win):
    rows, cols = win
    return frozenset([(r, c) for r, c in zip(LINE, rows) if c is not None] +
                     [(r, c) for c, r in zip(LINE, cols) if r in (-2, 2)])


def ordered(a):
    return len(a), sorted(a)


@cache
def sets(t, k, direction=0):
    yes, no = {}, {}
    for win in windows(direction):
        w = ports(win, direction)
        z = code(w, k, t)
        ok = sum(map(abs, w[0, 0])) == 1 and w[0, 0][k]
        (yes if ok else no).setdefault(z, []).append(arcs(win))
    for part in (yes, no):
        for a in part.values():
            a.sort(key=ordered)
    return yes, no


@cache
def masks(t, k, off=False):
    yes, no = sets(t, k)
    neg = set(no)
    if off:
        for direction in [-1, 1]:
            extra, remote = sets(t, k, direction)
            assert not extra
            neg.update(remote)
    return minimal(x ^ y for x in yes for y in neg)


def rows(t, off=False):
    return minimal(u for k in range(4) for u in masks(t, k, off))


def compatible(edges):
    for side in zip(*edges):
        counts = [side.count(x) for x in LINE]
        if max(counts) > 1:
            return False
    return all(sum(x in e for e in edges) <= 2 for x in (-2, 2))


def kind(yes, no):
    if compatible(yes | no):
        return 'gate'
    if len(yes-no) == len(no-yes) == 1:
        ((a, b),), ((c, d),) = yes-no, no-yes
        if (a in LINE and b in LINE and compatible(yes)
                and ((a == c and d not in LINE) or (b == d and c not in LINE))):
            return 'move'
    return None


def witness(t, k, u):
    yes, no = sets(t, k)
    for limit in range(1, 7):
        for x in yes:
            for v in yes[x]:
                if len(v) > limit:
                    break
                for w in no.get(x ^ u, []):
                    if len(w)+len(v) > limit:
                        break
                    how = kind(v, w)
                    if how is not None:
                        return how, v, w
    raise AssertionError((t, k, labels(t, u)))


@cache
def best(clauses):
    """All minimum transversals. Every candidate hits the first clause."""
    if not clauses:
        return (0,)
    assert clauses[0]
    pool = set()
    for i in range(clauses[0].bit_length()):
        d = 1 << i
        if clauses[0] & d:
            pool.update(d | u for u in best(tuple(x for x in clauses if not (x & d))))
    low = min(map(int.bit_count, pool))
    return tuple(sorted(z for z in pool if z.bit_count() == low))


@cache
def packing(clauses):
    if not clauses:
        return ()
    x, *rest = clauses
    use = (x,) + packing(tuple(t for t in rest if not (t & x)))
    return max(use, packing(tuple(rest)), key=len)


def bundles(t, clauses):
    # If both bits of a chosen label are supplied, merge the columns.
    return minimal(sum(1 << i for i in range(8*t) if u & (3 << (2*i))) for u in clauses)


def check(t, verbose=False):
    modes = []
    for k in range(4):
        for u in masks(t, k):
            how, v, w = witness(t, k, u)
            modes.append(how)
            if verbose:
                print('BRTL'[k], labels(t, u), how, sorted(v), sorted(w))
    main = rows(t)
    answers = best(main)
    chosen = answers[0]
    disjoint = packing(main)
    assert sum(g.bit_count() for g in disjoint) == sum(disjoint).bit_count()
    assert len(disjoint) == chosen.bit_count()
    assert all(z & chosen for z in main)
    whole = best(bundles(t, main))
    print(t, len(modes), modes.count('move'), len(main),
          len(disjoint), len(answers), whole[0].bit_count(), len(whole))
    if verbose:
        print('one minimum', labels(t, chosen))
        print('packing', [labels(t, g) for g in disjoint])


def numbered(x):
    return [i for i in range(x.bit_length()) if (x >> i) & 1]


def certificate():
    yield '-- Finite certificates'
    for t in range(2, 10):
        main = rows(t)
        for unit, tests in [('bits', main), ('sites', bundles(t, main))]:
            name = f'{unit}{t}'
            pack = packing(tests)
            answer = numbered(best(tests)[0])
            assert len(pack) == len(answer)
            yield ''
            for key, rs in [('Rows', tests), ('Pack', pack)]:
                yield f'def {name}{key} : Rows := ['
                for i, x in enumerate(rs):
                    suffix = ',' if i+1 < len(rs) else ']'
                    yield '  '+str(numbered(x))+suffix
            yield f'def {name}Set : List Nat := {answer}'
            yield f'theorem {name} : optimal {name}Rows {name}Set {len(answer)} := by'
            yield f'  apply sound (pack := {name}Pack)'
            yield '  decide +kernel'
            yield '#print axioms '+name
    yield ''
    yield 'end ShellPack'


if __name__ == '__main__':
    assert len(set(map(arcs, windows()))) == sum(1 for _ in windows())
    print('diagonal patterns', sum(1 for _ in windows()))
    print('t tests moves union bits choices sites choices')
    for r in range(2, 10):
        check(r, str(r) in sys.argv[1:])
    cert = list(certificate())
    lines = (HERE / 'Packing.lean').read_text().splitlines()
    assert lines[-len(cert):] == cert
    print('all sixteen Lean certificate tables agree')
