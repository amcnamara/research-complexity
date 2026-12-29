"""Author checks for asymmetric selector intervals and printed slot costs."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import runpy
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def charges():
    # d weak fields read up to two children. A repeated index
    # was assigned at most w slots per field. For each child,
    # vary its assigned population and whether it has a weak name.
    rows = tight = blocks = needed = 0
    for w in range(1, 11):
        for n in range(2*w+1):
            split = (min(n, w), max(n-w, 0))
            assert sum(split) == n and max(split) <= w
        children = [(n, False) for n in range(2*w+1)] + [
            (n, True) for n in range(w+1)]
        for d in range(3):
            for pair in product(children, repeat=d):
                t = sum(n for n, _ in pair)
                h = sum(n for n, mixed in pair if mixed)
                forced = d > 0 and min(n for n, _ in pair) > w
                assert t+h <= 2*w*d
                for ell in range(2*w+1 if not d else 1):
                    for v in range(t + (2-d)*w - ell + 1):
                        extra = max(0, v-2*w) if forced else 0
                        left = 2*t+v+h+ell
                        assert left <= (2+4*d)*w + extra
                        rows += 1
                        blocks += extra > 0
                        needed += left > (2+4*d)*w
                        tight += h > 0 and left == (2+4*d)*w
    assert tight and 0 < needed < blocks
    print(rows, "row counts,", tight, "tight with a mixed child,",
          blocks, "with block excess,", needed, "failing without it")

    # Per-position surplus and suffix comparison. A slot in R is
    # either weak, in a full row, or beside a weak name.
    states = 0
    for records in product(("J", "weak", "full", "beside"), repeat=3):
        j = records.count("J")
        r = 3-j
        for active in (0, 1):
            for paid in product((0, 1), repeat=r):
                a = r-sum(paid)
                cost = 2*(r-a)+active*(3-a)
                err = 3*max(0, a-1) if active else 2*a
                assert 2*r + (active and a == 0) <= cost + err
                states += 1
        remainder = 6*(j >= 2) + records.count("weak")
        assert 2*j <= records.count("full") + records.count("beside") + remainder
    print(states, "position charges over 64 map and field patterns")

    # The old pooled boundary cannot meet both new tests for any
    # nonnegative incidence totals. At the new boundary the tests
    # alone do not rule out balanced counts with no mixed children.
    earlier = Fraction(16, 9)
    assert 20*earlier < 36
    bound = Fraction(9, 5)
    assert 2*3 == 2*bound + 4*(2*bound-3)
    assert 2*(bound-earlier) == Fraction(2, 45)
    print("numerical length boundary", 2*bound, "improvement", 2*(bound-earlier))


def move(gates, chosen, selectors, begin, end):
    # Permute the middle only. The original fixture's first four
    # ordinary wires are selected by its last four middle wires.
    t = len(chosen)
    at = dict(zip(chosen, range(begin, begin+t)))
    at.update(zip(selectors, range(end-t, end)))
    free = iter(range(begin+t, end-t))
    order = [at[i] if i in at else next(free) for i in range(begin, end)]
    order = list(range(begin)) + order + list(range(end, len(gates)))
    assert sorted(order) == list(range(len(gates)))
    new = {old: i for i, old in enumerate(order)}
    moved = [None]*3
    for i, old in enumerate(order[3:], 3):
        a, b, tab = gates[old]
        assert new[a] < i and new[b] < i
        moved.append((new[a], new[b], tab))
    for i, selected in enumerate(chosen):
        assert moved[selectors[i]][1-i%2] == selected
    return moved


def endpoints(fg):
    assert fg[0][0] != 0 and fg[0][1] == fg[fg[0][0]][1] == 0
    edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
    heads = {v for _, v in edges}
    tails = {u for u, _ in edges}
    signed = {(x, int(x in tails)-int(x in heads), x >> 2)
              for x in (tails ^ heads) if x}
    return edges, signed


def single_suffix():
    # All bits of both names at a middle gate receive the same tag.
    # J is available only in the first half. These tags are an
    # adversarial order test, with no assertion of projection validity.
    six = runpy.run_path(str(HERE.parent / "bit-leading-length/six_check.py"))
    circuit = six["fixture"]()
    t, s = 4, 2048
    begin, end = 256*t, s-16*t
    cut = (begin+end)//2
    table = [six["bits"](i, 3) for i in (1, 2, 4, 7)]
    roles = [0, 1, 2, 0]
    addr, other = [3, 0, 1, 2], [0, 2, 3, 1]
    prints = promised = skipped = 0
    for period in (1, 2, 3, 11, 37, None):
        j = [i for i in range(begin, cut) if period and (i-begin) % period == 0]
        assert all(i < cut for i in j)
        late = list(range(end-t, end))
        plans = [(list(range(cut, cut+t)), late),
                 ([begin, cut-1, cut, end-2*t], late)]
        if len(j) >= 2*t:
            early = j[-t:]
            assert max(j) < cut  # no J selector can reach the late companions
            plans.append((list(range(early[0]-t, early[0])), early))
        else:
            skipped += 1
        for gates, selectors in plans:
            assert max(gates) < min(selectors)
            for flags in product((0, 1), repeat=3):
                demand = [table[a][r] ^ (1-flags[r]) for a, r in zip(addr, roles)]
                before = circuit(table, addr, other, roles, demand)
                after = move(before, gates, selectors, begin, end)
                fg = [six["proposals"](after, x) for x in range(8)]
                ref = [six["proposals"](before, x) for x in range(8)]
                assert fg == ref
                edges, signed = endpoints(fg)
                assert (edges, signed) == endpoints(ref)
                prints += 1
                if flags in six["PATH"]:
                    path = six["PATH"][flags]
                    assert edges == set(zip(path, path[1:]))
                    assert signed == {(path[-1], -1, int(all(flags)))}
                    promised += 1
    assert skipped == 1
    print(prints, "ordered sources preserving every signed endpoint,",
          promised, "promised control paths")


def replay():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    subprocess.run([sys.executable, "-B", "gate_check.py"], cwd=HERE, check=True)
    charges()
    single_suffix()
    project = next(p / "lean" for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    for file in ("Gate.lean", "Balance.lean"):
        subprocess.run([lean, HERE / file], cwd=project, check=True)


if __name__ == "__main__":
    replay()
