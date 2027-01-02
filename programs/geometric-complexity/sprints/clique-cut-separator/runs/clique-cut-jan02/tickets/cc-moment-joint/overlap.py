"""Replay the product rule with no supplied primary labels or states."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random
from pathlib import Path
import sys
from probe import draws
from recover import parts

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "reports"))
from outside_history import compress, summary


def read(y):
    k, r = len(y), len(y)//3
    bg = min(y[i][j] for i, j in combinations(range(k), 2))
    mass = Q(sum(map(sum, y)) - k*(k-1)*bg, r*(r-1))
    if mass == 0:
        return
    z = [[(t-bg)/mass if i != j else Q() for j, t in enumerate(row)]
         for i, row in enumerate(y)]
    h = [sum(row)/(r-1) for row in z]
    for height in sorted(set(h)-{0, 1}):
        core = {i for i, v in enumerate(h) if v == height}
        blocks = list(parts(core, lambda i, j: not z[i][j]))
        samples = []
        for a in blocks:
            q = sum(h[i] for i in a)
            if q not in (1, 2):
                break
            prob = {(i,): h[i] for i in a} if q == 1 else {
                (i, j): z[i][j] for i, j in combinations(a, 2) if z[i][j]}
            if sum(prob.values()) != 1:
                break
            samples.append(prob)
        if len(samples) != len(blocks):
            continue
        # Every local event is a subset of the at most quadratic list of draws.
        def probability(events):
            return prod((sum((p[e] for e in a), Q()) for a, p in zip(events, samples)), start=Q(1))
        cols = []
        for i in range(k):
            for sign in (0, 1):
                if i in core:
                    allowed = [{e for e in p if i not in a or i in e}
                               for a, p in zip(blocks, samples)]
                else:
                    allow = {v for v in core if (h[v]-z[i][v] if sign else z[i][v]) > 0}
                    allowed = [{e for e in p if set(e) <= allow} for p in samples]
                if probability(allowed) == (1-h[i] if sign else h[i]):
                    cols.append((sign, allowed))
                    break
                if i in core:
                    break
            else:
                break
            if len(cols) != i+1:
                break
        if len(cols) != k:
            continue
        correct = True
        for i, j in combinations(range(k), 2):
            a, x = cols[i]
            b, u = cols[j]
            q = probability([v & w for v, w in zip(x, u)])
            if a:
                q = (1-h[j] if b else h[j])-q
            if b:
                q = h[i]-q
            if q != z[i][j]:
                correct = False
                break
        if correct:
            yield samples, cols, h, z


def small_list(samples, cols, h, z):
    k = len(cols)
    coords = [()] + [(i,) for i in range(k)] + list(combinations(range(k), 2))
    rows = [(frozenset(), (), (Q(1),)*len(coords), Q(1))]
    cuts = 0
    for step, p in enumerate(samples):
        new = []
        for e, prob in p.items():
            ok = [e in a[step] for _, a in cols]
            mult = [int(all(ok[i] for i in s)) for s in coords]
            for _, hist, c, w in rows:
                new.append((frozenset(), hist+(e,), tuple(x*y for x, y in zip(c, mult)), w*prob))
        old = summary(new)
        rows, n = compress(new, len(coords))
        assert summary(rows) == old
        cuts += n
    atoms = [[int(c[1+i]) ^ bit for i, (bit, _) in enumerate(cols)] for _, _, c, _ in rows]
    assert all(sum(row) == k//3 for row in atoms)
    for i in range(k):
        assert sum(row[i]*item[-1] for row, item in zip(atoms, rows)) == h[i]
    for i, j in combinations(range(k), 2):
        assert sum(row[i]*row[j]*item[-1] for row, item in zip(atoms, rows)) == z[i][j]
    return len(rows), cuts


def observed(rows, k, with_uniform):
    encoded = [0]*k
    perm = Random(k).sample(range(k), k)
    count = 0
    for row in rows:
        assert len(row) == k//3
        for v in row:
            encoded[perm[v]] |= 1 << count
        count += 1
    scale = (2**60 * comb(k, k//3) if with_uniform else 1)
    offset = (count * comb(k-2, k//3-2) if with_uniform else 0)
    y = [[0]*k for _ in range(k)]
    for i, j in combinations(range(k), 2):
        v = scale*(encoded[i] & encoded[j]).bit_count()+offset
        cancel = 1 << ((i+2*j) % 37)
        y[i][j] = y[j][i] = (v+cancel)-cancel
    return y


def network(bits, edges, r):
    # Independent construction by enumerating the clean law for small instances.
    for d in product(*[list(draws(bit)) for bit in bits]):
        row, pos = set(), 0
        for a, b in d:
            row.update([pos+a, pos+8+b])
            pos += 16
        for i, j in edges:
            for p, q in product(range(3), repeat=2):
                data = [(d[i][0], p), (d[i][1], p), (d[j][0], q), (d[j][1], q)]
                row.add(pos + sum(((u >> t) & 1) << a for a, (u, t) in enumerate(data)))
                pos += 16
        row.update(range(pos, pos+r-len(row)))
        yield row


def common_event(n):
    for x in product(range(3), repeat=n):
        yield {3*i+j for i, j in enumerate(x)} | {3*n+int(any(x))}


if __name__ == "__main__":
    for bits, edges, r in [([0, 1], [(0, 1)], 85), ([1, 0, 0], [(0, 1), (1, 2)], 160)]:
        for uniform in (False, True):
            y = observed(network(bits, edges, r), 3*r, uniform)
            recovered = next(read(y))
            assert len(recovered[0]) == len(bits)
            assert all(len(p) == 32 for p in recovered[0])
            print("Network, uniform, pair checks", bits, uniform, comb(3*r, 2))
    for n in (4, 5):
        y = observed(common_event(n), 3*(n+1), True)
        recovered = next(read(y))
        assert len(recovered[0]) == n
        print("Histories, retained masks, deletions", 3**n, *small_list(*recovered))
