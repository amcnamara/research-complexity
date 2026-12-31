"""Exact tests of the price identities and paired reversals. No graph for L is used."""

from fractions import Fraction
from itertools import combinations, product
from random import Random

from suppliers import defect
from transport import clip, fields, permute, tuples


def rank(rows):
    basis = {}
    for source in rows:
        r = list(map(Fraction, source))
        for i, v in enumerate(r):
            if not r[i]:
                continue
            if i not in basis:
                basis[i] = [x / r[i] for x in r]
                break
            r = [x - r[i]*y for x, y in zip(r, basis[i])]
    return len(basis)


def price(k, gs):
    scales = [64**j for j in reversed(range(len(gs)))]
    return sum(scales), {s: sum(v*(1 if len(s) == 1 else -2)
                              for g, v in zip(gs, scales) if s.issubset(g))
                         for s in fields(k)}


def collapse(k, a, y):
    ids = range(k)
    singles = [y[frozenset([i])] for i in ids]
    u = [max(0, v) for v in singles]
    z = sorted(u, reverse=True)
    E = sum(defect(singles, i, j, y[frozenset([i, j])]) for i, j in combinations(ids, 2))

    def width(v):
        return max(0, v-16*k*E)

    heights = [width(v) if i == 0 else min(width(v), max(0, 4*(z[i-1]-v)-v))
               for i, v in enumerate(z)]
    amounts = [max(min(width(w), max(0, 2*w-8*abs(v-w))) for w in u) for v in u]
    out = {frozenset([i]): singles[i]-amounts[i] for i in ids}
    for i, j in combinations(ids, 2):
        s = frozenset([i, j])
        shared = min(amounts[i], amounts[j], max(0, u[i]+u[j]-3*abs(u[i]-u[j])-E))
        out[s] = y[s]+2*shared
    # Independent partition into bands, checking every coordinate of the identity.
    bands = {}
    for v in z:
        if width(v):
            band = frozenset(i for i, w in enumerate(u) if 4*abs(w-v) < v)
            bands[band] = max(bands.get(band, 0), v)
    for g, h in combinations(bands, 2):
        assert g.isdisjoint(h)
    assert sum(heights) == sum(width(v) for v in bands.values())
    for s in fields(k):
        d = sum(width(v) for g, v in bands.items() if s <= g)
        assert y[s]-out[s] == d*(1 if len(s) == 1 else -2)
    for g, v in bands.items():
        for i in g:
            assert abs(singles[i]-v) <= E
            for j in ids:
                if j != i:
                    f = y[frozenset([i, j])]
                    assert f <= -2*v+9*E if j in g else abs(f) <= 2*E
        for m in range(2, len(g)+1):
            bound = (m-1)*(-v-E-2*k*E) + m*(m-1)//2*(2*v-9*E)
            assert bound >= (1-m)**2*width(v)
    return a-sum(heights), out


def controls(k, y):
    arrays = [y.copy(), y.copy()]
    perms = [list(range(k)), list(range(k))]
    clean = [True, True]
    cap = None
    for i in range(0, k-3, 4):
        block = list(range(i, i+4))
        b = max(abs(v) for s, v in y.items() if not s.isdisjoint(block))
        z = max([0]+[y[frozenset([h])] for h in block])
        d = 4*y[frozenset([i+2])]-2*z
        c = 32*abs(d) if cap is None else min(cap, 32*abs(d))
        u = max(0, c-4*b) if d > 0 else 0
        cap = min(c, 2*max(0, c-8*b))
        tr = list(range(k))
        tr[i:i+4] = block[2:]+block[:2]
        for side, w in enumerate((u, max(0, u-2*b))):
            if w:
                clean[side] &= w >= 2*b
                perms[side] = [perms[side][h] for h in tr]
            moved = permute(tr, arrays[side])
            arrays[side] = {s: v+clip(moved[s]-v, w) for s, v in arrays[side].items()}
            if clean[side]:
                assert arrays[side] == permute(perms[side], y)
    assert any(clean)
    return clean, arrays, perms


def run():
    rng = Random(747)
    k = 5
    steps = terminal = 0
    for gs in tuples(set(range(k))):
        terminal += 1
        for j in range(1, len(gs)+1):
            a, y = price(k, gs[:j])
            x, rem = collapse(k, a, y)
            assert x == 0 and all(v == 0 for v in rem.values())
            clean, images, perms = controls(k, y)
            assert all(clean) and perms[0] == perms[1]
            assert collapse(k, a, images[0]) == (x, rem)
            steps += 1
        collapse(k, 10**6*a, {s: 10**6*t+rng.randint(-5, 5) for s, t in y.items()})
    print("truncations and terminal perturbations", steps, terminal)
    for k in range(3, 10):
        rows = []
        for r in range(1, k+1):
            batch = []
            for g in combinations(range(k), r):
                a, y = price(k, [g])
                batch.append([a, *y.values()])
            if 2 <= r <= k-2:
                assert rank(batch) == k*(k-1)//2
            rows.extend(batch)
        assert rank(rows) == 1+k*(k+1)//2
    print("all and fixed-size group ranks checked through", k)
    for _ in range(400):
        k = 12
        y = {s: rng.randint(-20, 20)*(1 if len(s) == 1 else rng.randrange(1, 240))
             for s in fields(k)}
        controls(k, y)
        collapse(k, 17, y)
    for m in range(1, 7):
        k = 4*m
        refs = [list(range(i, i+2)) for i in range(0, k, 2)]
        normals = []
        for bits in product((0, 1), repeat=m):
            gs = [refs[i ^ bits[i//2]] for i in range(2*m)]
            a, y = price(k, gs)
            clean, images, perms = controls(k, y)
            assert all(clean) and perms[0] == perms[1] and images[0] == price(k, refs)[1]
            assert collapse(k, a, images[0]) == (0, dict.fromkeys(y, 0))
            raw = {perms[0][i] for i in range(k) if i % 4 in (0, 3)}
            x = [int(4*i in raw) for i in range(m)]
            normals.append([1]+x+[v*w for v, w in combinations(x, 2)])
        assert rank(normals) == 1+m*(m+1)//2
        print("blocks, orders, projected span", m, len(normals), rank(normals))


if __name__ == "__main__":
    run()
