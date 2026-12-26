"""Exact deletion checks and finite controls for the extra transversal pools."""
from pathlib import Path
import runpy
from random import Random

here = Path(__file__).parent
sel = runpy.run_path(str(here / "selection.py"))
a = sel["a"]
monotone = sel["monotone"]
S, B, graph, N, MAIN = (a[k] for k in ("S", "B", "graph", "N", "MAIN"))


def submasks(mask):
    x = mask
    while True:
        yield x
        if x == 0:
            break
        x = (x-1) & mask


def deletion():
    # On a fixed marked row, use marginal deletion tau=1/4 and
    # the other row marked with p=1/2 and retained with q=1/2.
    bias = noise = 0
    for f in monotone():
        for row in (3, 12):
            other = row ^ 15
            for x in range(16):
                if not f[x]:
                    continue
                fail = weighted = forced = 0
                for D in submasks(row):
                    for Z in submasks(other):
                        w = 3**(2-D.bit_count()) * (1 + 4*(Z == 0))
                        fail += w*(not f[(x & ~D) | Z])
                        weighted += w*D.bit_count()*(not f[(x & ~D) | Z])
                        for i in submasks(row):
                            if i.bit_count() == 1:
                                forced += w*(not f[(x & ~(D | i)) | Z])
                assert forced == 4*weighted
                # E|D|=1/2 and total scaled probability is 128.
                assert (2*weighted - fail)**2 <= 2*128**2
                bias += 1
        # Compare the downward coupling with the difference of product means.
        for live in range(16):
            n = live.bit_count()
            for fixed in submasks(15 ^ live):
                drop = before = after = 0
                for x in submasks(live):
                    z = fixed | x
                    before += f[z]*2**n
                    after += f[z]*3**(n-x.bit_count())
                    for D in submasks(live):
                        drop += f[z] - f[z & ~D]
                assert drop == before - after
                assert drop**2 <= n*16**n  # 2 d sqrt(n), d=1/2
                noise += 1
    return bias, noise


def collision():
    # All marked rows and retained labels on a 3 by 3 component.
    # Marginals p=1/2, q=1/2, including unused coin flips.
    freq = [0]*(1 << 9)
    for rm in range(8):
        mask = sum(7 << (3*i) for i in range(3) if (rm >> i) & 1)
        for coins in range(1 << 9):
            freq[coins & mask] += 1
    tot = sum(freq)
    checks = 0
    for p in sel["partitions"](3):
        for label in set(p):
            group = [i for i in range(9) if p[i % 3] == label]
            pairs = 0
            for i in group:
                for j in group:
                    if i >= j:
                        continue
                    both = (1 << i) | (1 << j)
                    count = sum(c for y, c in enumerate(freq) if y & both == both)
                    assert count * (8 if i//3 == j//3 else 16) == tot
                    checks += 1
                    pairs += count
            g = sum(1 << i for i in group)
            assert sum(c for y, c in enumerate(freq) if (y & g).bit_count() > 1) <= pairs
    return checks


def tails(rows, cols, x):
    # S=4 with one probe rank (3), one extra rank (4), one variant per
    # bundle, one private label. Transversal thresholds have rank two.
    horizontal, vertical = [[sum(i in x for i in v) for v in side]
                             for side in (rows, cols)]
    out = [n >= t for n in vertical for t in (1, 2)]
    out += [i in x for i in range(MAIN, N)]
    out += [i in x for i in range(MAIN+B, N)]
    required = []
    for p in range(B):
        pool = sum(min(horizontal[p+t*B], 2) for t in range(S))
        out.extend(pool >= t for t in range(1, 8))
        flag = pool >= 8
        for side in (horizontal, vertical):
            high = sum(n == 4 for n in side[p*S:(p+1)*S])
            out.extend(high >= t for t in (1, 3, 4))
            for value in [high >= 2] + [side[p+r*B] >= 3 for r in range(S)]:
                out.append(flag and value)
                flag = flag or value
        out.append(flag and (MAIN+p in x))
        required.append(flag or (MAIN+p in x))
    out.extend(required)
    assert len(out) == 2*N and sum(out) == 2*len(x)
    return out, required


def extra():
    edges = pivots = cuts = 0
    rng = Random(91)
    for sparse in (False, True):
        rows, cols, balanced = graph(sparse)
        for side, opposite in ((rows, cols), (cols, rows)):
            for p in range(B):
                block = set().union(*side[p*S:(p+1)*S])
                assert all(len(block.intersection(v)) <= 1 for v in opposite)
                primary = set().union(*(rows[p+t*B] for t in range(S)))
                assert len(primary & block) <= S
                cuts += 1
        for _ in range(12):
            order = list(range(N))
            rng.shuffle(order)
            x = set()
            y, _ = tails(rows, cols, x)
            for i in order:
                x.add(i)
                z, _ = tails(rows, cols, x)
                assert all(a <= b for a, b in zip(y, z))
                assert sum(a != b for a, b in zip(y, z)) == 2
                y = z
                edges += 1
        assert all(tails(rows, cols, balanced)[1])
        for i in balanced:
            _, req = tails(rows, cols, balanced-{i})
            assert [j for j, v in enumerate(req) if not v] == [(i//S) % B]
            pivots += 1
    return edges, pivots, cuts


if __name__ == "__main__":
    print("forced deletions, fair restrictions", deletion())
    print("pair probabilities", collision())
    print("extra ranks: edges, pivots, transversals", extra())
