"""Check the copy links and every permitted single-digit change by factorization."""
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


def fixture(k):
    size = 2*k+1
    want = size*(size+1)*(size+2)//3
    s = 1 << (want-1).bit_length()
    layout = model.Layout(k, s)
    assert layout.C == want
    even = iter(2*s+b for b in range(2*s) if b.bit_count() % 2 == 0)
    label = {1: 1} | {a: next(even) for a in range(2, want+1)}
    levels = {i: [label[a] for a in row] for i, row in layout.clock.items()}
    m = 4*s-1
    rows = {}
    for (h, a), (args, table) in layout.public.items():
        if a in label:
            assert table in ((0,), (1,), (0, 1), (0, 0, 0, 1))
            # All clock tables are symmetric in their arguments.
            row = tuple(sorted(label[j] for j in args)), table
            rows[h, label[a]] = model.round_trip(row, m.bit_length())
    return m, levels, rows


def link_test(left, right, prev, rows, can_cut):
    p = min(len(left), len(right))
    small = left if len(left) <= len(right) else right
    large = right if len(left) <= len(right) else left
    extra = len(large)-p
    for j in range(extra):
        assert rows[int(large is left), large[p+j]] == model.copy(small[p-extra+j])
    for j in range(p):
        assert rows[1, left[j]] == model.copy(right[(j+1) % p])
        args, table = rows[0, right[j]]
        if j == 0 and prev:
            assert table == (0, 0, 0, 1) and left[j] in args
            assert next(x for x in args if x != left[j]) in prev
        else:
            assert rows[0, right[j]] == model.copy(left[j])
    # P determines all X from Y. Given Y[0], work backwards from P's
    # wraparound to reconstruct Y[p-1] through Y[0] and retest its seed.
    cuts = [None] + (list(range(1, p)) if can_cut else [])
    for hit in cuts:
        for enabled in ((0, 1) if prev else (1,)):
            found = set()
            for initial in range(2):
                nxt = initial
                values = {initial}
                for j in reversed(range(p)):
                    nxt &= int(j != hit and (j != 0 or enabled))
                    values.add(nxt)
                if nxt == initial:
                    assert len(values) == 1
                    found.add(initial)
            assert found == ({0, 1} if hit is None and enabled else {0})


def checks(k):
    m, levels, rows = fixture(k)
    n = sum(map(len, levels.values()))
    ell = m.bit_length()
    core = set().union(*map(set, levels.values()))
    use = Counter(x for args, _ in rows.values() for x in args)
    L = len(levels)
    assert 1 in levels[k+2] and len(rows) == 2*n
    assert max(use.values()) == 2 and sum(use.values()) == 2*n-3*L-2
    assert all(rows[0, j] == model.ONE for j in levels[1])
    assert all(rows[1, j] == model.ZERO for j in levels[L])
    changed = set()
    possible = 0
    for i in range(1, L):
        left, right = levels[i], levels[i+1]
        eligible = k//2 <= i <= k
        link_test(left, right, levels.get(i-1), rows, eligible)
        if not eligible:
            continue
        assert k//8 < i < i+1 <= L-k//8
        for j in range(1, len(left)):
            possible += 1
            a, target = left[j], right[j]
            assert rows[0, target] == model.copy(a)
            assert model.value(rows[0, target], core.__contains__) == 1
            for t in range(ell-1):
                b = a ^ (1 << t)
                assert 1 <= b <= m and b not in core and use[b] == 0
                r = model.round_trip(model.copy(b), ell)
                assert model.value(r, core.__contains__) == 0
                pos = (target-1)*(6+2*ell)+2+ell-1-t
                assert pos not in changed
                changed.add(pos)
    assert len(changed) == possible*(ell-1)
    assert all(sum(len(levels[j]) for j in range(k//8+1, i-k//8+1)) >=
               sum(len(levels[j]) for j in range(k//4, 3*k//8+1))
               for i in range(k//2, k+1))
    print("k, m, copies, edits", k, m, possible, len(changed))


if __name__ == "__main__":
    for size in [8, 16]:
        checks(size)
