"""Two additional copies in a scaled instance of (18)."""
from pathlib import Path
import runpy
from random import Random

lib = runpy.run_path(str(Path(__file__).with_name("array.py")))
S, B, N, MAIN, graph = (lib[k] for k in ("S", "B", "N", "MAIN", "graph"))
H, V, total = N, N + MAIN, N + 2*MAIN


def extra_pool(side, base, x):
    return [sum(base+i in x for i in star) for star in side]


def network(rows, cols, x, probe=4):
    # At s=4 use probe rank 4 for a two-step gap and pool rank 3.
    # The gap-one control returns to probe rank 3 and pools rank 4.
    a, b = extra_pool(rows, 0, x), extra_pool(cols, 0, x)
    h, v = extra_pool(rows, H, x), extra_pool(cols, V, x)
    y = [t >= j for t in b for j in (1, 2)]
    y += [i in x for i in range(MAIN, total)]
    y += [i in x for i in range(MAIN+B, N)]
    # One four-bit batch per added star. Rank two goes to the primary pool.
    y += [t >= j for t in h+v for j in (1, 3, 4)]
    req = []
    for p in range(B):
        transversal = slice(S*p, S*(p+1))
        primary = range(p, B*S, B)
        value = sum(min(a[r], 2) for r in primary)
        value += sum(t >= 2 for t in h[transversal]+v[transversal])
        y.extend(value >= rank for rank in range(1, 17) if rank != 10)
        flag = value >= 10
        for side in (a, b):
            tail = sum(t >= 7-probe for t in side[transversal])
            y.extend(tail >= j for j in (1, 3, 4))
            for z in [tail >= 2] + [side[i] >= probe for i in primary]:
                y.append(flag and z)
                flag = flag or z
        y.append(flag and (MAIN+p in x))
        req.append(flag or (MAIN+p in x))
    y.extend(req)
    assert len(y) == 2*total and sum(y) == 2*len(x)
    return y, req


def check():
    rng = Random(230)
    edges = repairs = cuts = close = 0
    for sparse in (False, True):
        rows, cols, balanced = graph(sparse)
        for _ in range(6):
            order = list(range(total))
            rng.shuffle(order)
            x = set()
            y, _ = network(rows, cols, x)
            for i in order:
                x.add(i)
                z, _ = network(rows, cols, x)
                assert all(g <= h for g, h in zip(y, z))
                assert sum(g != h for g, h in zip(y, z)) == 2
                y = z
                edges += 1
        # Each bundle has two batch contributions and six batches one short.
        x = balanced.copy()
        for base, side in ((H, rows), (V, cols)):
            for j, star in enumerate(side):
                x.update(base+i for i in star[:3 if j % S == 0 else 1])
        assert all(network(rows, cols, x)[1])
        assert len(balanced) == 4*MAIN//8
        for i in balanced:
            p = (i//S) % B
            _, req = network(rows, cols, x-{i})
            assert [j for j, y in enumerate(req) if not y] == [p]
            for base, side in ((H, rows), (V, cols)):
                for star in side[S*p+1:S*(p+1)]:
                    for e in star[1:]:
                        assert all(network(rows, cols, (x-{i}) | {base+e})[1])
                        repairs += 1
            # With the extra copies fixed, try the same offset in every
            # listed probe column, omitting all forbidden rows.
            fixed_rows = set().union(*(rows[j] for j in range(p, B*S, B)))
            for choice in range(S):
                additions = {cols[j][choice] for j in range(p, B*S, B)}
                z = (x-{i}) | (additions - fixed_rows)
                assert not network(rows, cols, z)[1][p]
                cuts += 1
                close += network(rows, cols, z, probe=3)[1][p]
    assert 0 < close < cuts
    return edges, repairs, cuts, close


if __name__ == "__main__":
    print("four copies: edges, successful insertions, restricted failures, gap-one repairs", check())
