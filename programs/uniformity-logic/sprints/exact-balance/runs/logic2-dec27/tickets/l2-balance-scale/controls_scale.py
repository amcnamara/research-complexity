"""Replays of a concrete joint table and the pinned local square checks."""
from collections import defaultdict
from hashlib import sha256
from itertools import zip_longest
from pathlib import Path
import sys

here = Path(__file__).resolve()
clock = here.parents[1] / "l2-clock"
compiler = (here.parents[5] / "bounded-invariance" / "runs" / "logic-dec27" /
            "tickets" / "logic-clock-squares")
for file, digest in (
    (clock / "controls.py", "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"),
    (compiler / "replay.py", "41a1921e6d76802a5478d8f53781a438df3962a733fdaba9a7423a1792ed392a"),
    (compiler / "pointed.py", "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"),
):
    assert sha256(file.read_bytes()).hexdigest() == digest
sys.path[:0] = [str(clock), str(compiler)]
from controls import check_trace, fields, pack, rejects_parse, ticks
from replay import positions, rule, size
from integration import Letter
from squares import digits


# One old binary tape. Rows 4 and 5 are forbidden at the blank start.
# The two pairs of duplicate rows have separate indices.
old = [
    (0, 1, ((0, 1, 1),)), (0, 1, ((0, 1, 1),)),
    (1, 2, ((0, 1, -1),)), (2, 3, ((1, 0, 0),)),
    (0, 3, ((0, 1, -1),)), (0, 3, ((1, 1, 0),)),
    (0, 3, ((0, 1, 0),)), (2, 3, ((1, 0, 0),)),
]
q, scans, geom = 4, 2, 4*3*6*2*4*4
G = geom * 2 * scans * 6
D = 91 + 8*G*q*(len(old)+1+q*scans)
width = 2*max(16, D.bit_length())


def block(k):
    return 4*(1 << k)+2*k+1


def compile_rows(k):
    rows = [(u, (v, k), (op, (0, 2, 1))) for u, v, (op,) in old]
    for p in range(q):
        for x in range(scans):
            def add(src, dst, read, write, step):
                rows.append(((p, src), dst, ((x, x, 0), (read, write, step))))

            for i in range(k, 0, -1):
                add(i, (p, i-1), 0, 0, 1)
            add(0, (p, "R"), 0, 2, -1)
            add("R", (p, "R"), 0, 0, -1)
            add("R", (p, "C"), 2, 2, 1)
            add("C", (p, "C"), 1, 0, 1)
            add("C", (p, "R"), 0, 1, -1)
            add("C", (p, "E"), 2, 0, -1)
            add("E", (p, "E"), 0, 0, -1)
            add("E", p, 2, 0, 0)
    assert len({state for u, v, _ in rows for state in (u, v)}) == q*(k+5)
    assert len(rows) == len(old)+q*scans*(k+8)
    return rows


def run_paths(rows, k):
    """All paths of the acyclic old test, or of its literal expansion."""
    by_read = defaultdict(list)
    for i, (u, v, ops) in enumerate(rows):
        by_read[u, tuple(x for x, _, _ in ops)].append((i, v, ops))
    count = len(rows[0][2])
    paths = {}
    todo = [(0, (0,)*count, ((),)*count, (), ())]
    while todo:
        u, heads, tapes, word, trace = todo.pop()
        while True:
            if k and isinstance(u, int):
                assert len(trace) == len(word)*block(k)
                assert heads[1] == 0 and not any(tapes[1])
            if u == 3:
                assert word not in paths
                paths[word] = trace+((len(rows), heads, tapes),)
                break
            read = tuple(t[h] if h < len(t) else 0 for h, t in zip(heads, tapes))
            out = []
            for i, v, ops in by_read[u, read]:
                dest = tuple(h+mv for h, (_, _, mv) in zip(heads, ops))
                if min(dest) < 0:
                    continue
                if k:
                    assert dest[1] <= k+1
                written = []
                for h, t, (_, x, _) in zip(heads, tapes, ops):
                    written.append(t[:h]+(x,)+t[h+1:])
                    assert h <= len(t)
                ids = word+(i,) if i < len(old) else word
                out.append((v, dest, tuple(written), ids, trace+((i, heads, tapes),)))
            assert out
            if not isinstance(u, int):
                assert len(out) == 1
            todo.extend(out[1:])
            u, heads, tapes, word, trace = out[0]
            assert len(trace) <= 3*block(k)
    return paths


def shortcut(rows, k, extra):
    """A projected walk using the genuine first edge, then impossible scans."""
    ids, state = [6], rows[6][1]
    for aux in [0]*(k+1)+[2]+[1]*extra+[2, 2]:
        i, = [i for i, (u, _, ops) in enumerate(rows)
              if u == state and tuple(x for x, _, _ in ops) == (0, aux)]
        ids.append(i)
        state = rows[i][1]
    assert state == 3 and len(ids) == k+5+extra
    return tuple((i, (-1, -1), ((), ())) for i in ids+[len(rows)])


def check_square(rows, trace, headless):
    """Use the original two-tape product rule, including all boundaries."""
    table = dict(enumerate(rows))
    table[len(rows)] = (3, None, None)
    check = rule(table)
    w = len(trace)
    h, v = positions(w)
    ds = digits(w, w)
    grid = []
    for j, (tag, heads, tapes) in enumerate(trace):
        for i in range(w):
            data = (tag, *(t[i] if i < len(t) else 0 for t in tapes),
                    *(int(x == i) for x in heads))
            grid.append(Letter(i == 0, j == 0, (i > j)-(i < j), ds[j][i], data))
    failures = set()
    for j in range(w):
        for i in range(w):
            at = j*w+i
            try:
                check(grid[at], grid[j*w+(i-1) % w], grid[h[at]],
                      grid[(at-w) % (w*w)], grid[v[at]])
            except ValueError:
                failures.add(at)
    assert failures == ({0} if headless else set())
    c = size(10+G*len(table))
    assert c == 91+8*G*len(table)
    b = 1+sum(c-int(cell.x and cell.y) for t, cell in enumerate(grid)
              if t not in failures)
    assert c*w*w-b == (c-1 if headless else 0)
    return len(grid)


def replay():
    base = run_paths(old, 0)
    assert set(base) == {(6,), (0, 2, 3), (1, 2, 3), (0, 2, 7), (1, 2, 7)}
    cells = 0
    for k in range(1, 10):
        rows = compile_rows(k)
        expanded = run_paths(rows, k)
        assert expanded.keys() == base.keys()
        for word, trace in expanded.items():
            assert len(trace)-1 == (len(base[word])-1)*block(k)
            for (tag, h, t), (a, g, s) in zip(trace[::block(k)], base[word], strict=True):
                assert (tag if tag < len(rows) else len(old)) == a
                # A stay-and-copy can materialize an implicit trailing blank.
                assert h[:1] == g
                assert all(x == y for x, y in zip_longest(t[0], s[0], fillvalue=0))
            if k <= 2:
                cells += check_square(rows, trace, False)
        for extra in (0, 1, 11):
            cells += check_square(rows, shortcut(rows, k, extra), True)
    print("9 widths, 45 expanded accepting paths, 10 genuine and 27 projected squares")
    rows = compile_rows(width)
    c = size(10+G*(len(rows)+1))
    cap = size(10+G*q*(width+5)*(len(rows)+1))
    L = block(width)
    assert q*(width+5) <= c <= cap < 2**width and 4*c < L
    cells += check_square(rows, shortcut(rows, width, 3), True)
    print("total local cells", cells, "width, rows, letters, c, cap, L",
          width, len(rows), G*(len(rows)+1), c, cap, L)
    return c, L


def orders(c, L):
    """Test the size arithmetic on actual frames, without running a long timer."""
    yes = fields(1, 1, 3, 0)
    dead = fields(2, 1, 3, 0)
    good = [pack(yes, "", 0), pack(yes, "010", 2)]
    bad = ["", "1", pack(yes, "", 0)+"0", pack(yes+"0", "0", 0)]
    assert all(check_trace(y, []) for y in good)
    assert all(rejects_parse(y) for y in bad)
    no = [pack(dead, "", 0), pack(dead, "1", 10)]
    assert all(not check_trace(y, []) for y in no)
    for d in (2, 7, 13):
        prev = 0
        for y in sorted(good+bad+no, key=lambda x: (len(x), x)):
            t = ticks(int("1"+y, 2), d)
            side = L*t+1
            n = 2*c*side**2
            assert n > prev and side**2 % L == 1
            assert n.bit_length() <= ((2*c).bit_length()
                                       + 2*(L.bit_length()+(len(y)+2)*d+2))
            assert L*t >= q*(width+5)
            assert n-(2*(c*(side**2-1)+1)) == 2*(c-1)
            prev = n
    print("24 order checks including 12 malformed inputs")


def windows():
    """Numerical stress test of both alternatives of StructureLaw in Window.lean."""
    checked = 0
    for c in range(3, 17):
        L = 4*c+1
        K = (L+1)**2
        for h in range(c):
            N = c*K+h
            clean, silent = set(), set()
            for m in range(K-3, K+4):
                for a in range(1, 3*c+1):
                    # In a clean union allow any area with the necessary residue.
                    for d in sorted({c-1, c, c+1} | ({0} if m % L == a % L else set())):
                        spare = 2*N+a-2*c*m
                        for j in range(1, spare+1):
                            r = spare-j
                            if d == 0 and r == 1:
                                continue
                            b = c*m-a-d+int(j == 1)
                            checked += 1
                            if abs(N-b) <= c-1:
                                assert a == 1 and m == K
                                if d:
                                    assert j == 1 and r == 0 and d == c-1
                                (silent if d else clean).add(N-b)
            assert clean == ({h, h+1} if 0 < h < c-1 else {h})
            assert silent == ({c-1} if h == 0 else set())
    print(checked, "ledger checks across all offsets for c from 3 through 16")


if __name__ == "__main__":
    orders(*replay())
    windows()
