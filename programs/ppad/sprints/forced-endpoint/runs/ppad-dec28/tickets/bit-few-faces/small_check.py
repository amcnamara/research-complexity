"""Separate controls for box votes and the three placements in small.md."""
from collections import Counter
from hashlib import sha256
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
from types import ModuleType


def fixture():
    # bit-succinct-seam/routing.py at c0b6412568df691ae070706fa38f1510439fa803
    path = Path(__file__).resolve().parents[1] / "bit-succinct-seam" / "routing.py"
    data = path.read_bytes()
    assert sha256(data).hexdigest() == (
        "15dbd5c10483f0cbf5eaa827d10961baee1ef5576a242147a26a2fc9f91dd964")
    mod = ModuleType("pinned_tiles")
    exec(compile(data, str(path), "exec"), mod.__dict__)
    return mod


def votes():
    # Two boxes per half, unrestricted radius and both signs. No geometry
    # assumed beyond the three constraints on the resulting face multiset.
    checked = Counter()
    for f in (1, 3, 5):
        for faces in combinations_with_replacement(product(range(4), (-1, 1)), f):
            z = [sum(s for j, s in faces if i == j) for i in range(4)]
            totals = [sum(z[:2]), sum(z[2:])]
            if sum(totals) != 1 or sum(map(abs, totals)) != sum(map(abs, z)):
                continue
            if any(totals[i//2] == 0 for i, _ in faces):
                continue
            bit = totals[1] > 0
            active = [(i, u) for i, u in enumerate(z) if u]
            assert sum(abs(x) for i, x in active) <= f
            assert all(((i//2) ^ (u < 0)) == bit for i, u in active)
            assert sum(u for i, u in active if (i//2) ^ (u < 0)) == bit
            if f <= 3:
                assert all(i//2 == bit for i, s in faces if s > 0)
                for i, s in faces:
                    assert ((i//2) ^ (z[i] < 0)) == bit
                    if s < 0:
                        assert sum(v > 0 for _, v in faces) == 2
            checked[f] += 1
    print("legal box multisets", sorted(checked.items()))


def placements():
    r = fixture()
    halves = r.tile_check()
    v = 4
    colors = tuple(i >> 1 for i in range(v))
    n = 8*v
    t = 2*n+2
    coarse = t//2
    fixed = 2*v+1
    totals = Counter()
    for k in range(1, v):
        for seq in permutations(range(1, v), k):
            edges = dict(zip((0,)+seq, seq))
            last = seq[-1]
            bit = colors[last]
            _, agree, count = r.verify(edges, colors, halves)
            assert agree and count == 1
            # The two inserted opposite faces are inspected inside verify.
            # They have no unmatched ports and are not included in count.
            _, agree, count = r.verify(*r.triple(edges, colors), halves, insert=True)
            assert agree and count+2 == 5

            # Two forward copies and a fixed negative source.
            succ = dict(edges)
            succ.update((a+v, b+v) for a, b in edges.items())
            pred = {b: a for a, b in succ.items()}
            labels = list(colors*2)+[0]*(n-2*v)
            labels[v] = 1
            _, _, count = r.verify(succ, labels, halves)
            assert count == 3
            z = Counter()
            for x in range(2*t):
                if x in (t-1, t):
                    continue  # no full faces in the two-box inlet
                state = r.local_state(x, 0, succ, pred, labels)
                signs, _ = r.tile(state)
                if signs:
                    z[x//coarse] += sum(signs)
                if x == fixed:
                    assert signs == (-1,)
                    board = r.ordinary(r.S, state)
                    assert tuple(board[p] for p in ((17, 35), (18, 36), (17, 36))) == (2, 1, 0)
            assert dict(z) == ({0: -1, 2: 2} if bit else {0: 1})
            assert (z[2] > 0) == bit
            totals[bit] += 1
    print("three placements per path, by forced bit", sorted(totals.items()))


if __name__ == "__main__":
    votes()
    placements()
