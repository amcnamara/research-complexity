"""Finite diagnostics for the two-path construction.

The small test sizes exercise algebraic identities, not the asymptotic
transfer estimates. Requires NumPy.
"""
from itertools import combinations, product
import numpy as np


def bits(width):
    return ((np.arange(1 << width)[:, None] >> np.arange(width-1, -1, -1)) & 1).astype(np.int8)


def boundary(order, prefix):
    active = set(prefix)
    return [i for i, (u, v) in enumerate(zip(order, order[1:]))
            if (u in active) != (v in active)]


def all_cuts():
    # K4 split as two ordered paths. One group element per segment,
    # two slots per edge, with a shift bit then two sign bits.
    orders = [[0, 1, 2, 3], [2, 0, 3, 1]]
    n, m = 4, 2
    length = (n-1)*3
    total = 2*length
    tau = np.array([-1, 1, 1, 1], dtype=np.int8)
    b = bits(total).reshape(-1, 2, n-1, 3)
    # Nonconstant initial row [1,-1] to exercise a shift in a
    # single transformation. Same uniform endpoint distribution.
    for init in (np.array([1, 1]), np.array([1, -1])):
        z = init[b[:, :, :, 0]] * (1-2*b[:, :, :, 1])
        signs = np.tile(tau, (len(z), 1))
        for i, path in enumerate(orders):
            for e in range(n-1):
                for v in path[e:e+2]:
                    signs[:, v] *= z[:, i, e]
        target = (signs == -1).sum(axis=1)-1
        assert min(target) == 0 and max(target) == 2
        for k in range(total+1):
            a = int(k >= length)
            order = orders[a]
            # Reverse the suffix transformations from output slot 0.
            post = bits(total-k)
            rows, cols = 1 << k, 1 << (total-k)
            unshifted = np.zeros((cols, 2, n-1), dtype=np.int8)
            scale = np.ones_like(unshifted)
            for site in reversed(range(k, total)):
                segment, j = divmod(site, length)
                e, digit = divmod(j, 3)
                if digit:
                    at = (unshifted[:, segment, e] == digit-1)
                    scale[at, segment, e] *= 1-2*post[at, site-k]
                else:
                    unshifted[:, segment, e] ^= post[:, site-k]
            # Apply actual prefix bits in order.
            pre = bits(k)
            state = np.tile(init, (rows, 2, n-1, 1))
            for site in range(k):
                segment, j = divmod(site, length)
                e, digit = divmod(j, 3)
                if digit:
                    state[:, segment, e, digit-1] *= 1-2*pre[:, site]
                else:
                    sel = (pre[:, site] == 1)
                    state[sel, segment, e] = state[sel, segment, e, ::-1]
            other = 1-a
            down = np.zeros((rows, cols), dtype=np.int8)
            same = np.ones_like(down)
            previous = np.ones_like(down)
            for i in range(1, n+1):
                pref = order[:i]
                fixed = boundary(orders[other], pref)
                aa = np.full(rows, tau[pref].prod(), dtype=np.int8)
                cc = np.ones(cols, dtype=np.int8)
                for edge in fixed:
                    if other < a:
                        aa *= state[:, other, edge, 0]
                    else:
                        cc *= scale[:, other, edge]*init[unshifted[:, other, edge]]
                if i == n:
                    current = -np.ones_like(previous)
                else:
                    cc *= scale[:, a, i-1]
                    index = unshifted[:, a, i-1]
                    # The two indicators from four nonnegative terms each.
                    indicators = []
                    for desired in (1, -1):
                        val = np.zeros_like(down)
                        for slot, sign in product(range(m), (1, -1)):
                            left = (aa*state[:, a, i-1, slot] == desired*sign)
                            right = (cc == sign) & (index == slot)
                            val += left[:, None] & right[None, :]
                        indicators.append(val)
                    pos, neg = indicators
                    assert np.all(pos+neg == 1)
                    current = pos-neg
                down += 2*((previous == -1) & (current == 1))
                same += (previous == current)
                previous = current
            assert np.array_equal(down.ravel(), target)
            assert np.all(down+same == n)
        print(f"initial {init}, {2*len(b)} output words at each of {total+1} cuts")


def periods():
    for m in (2, 4, 8, 16):
        def shifts(b):
            return {((b >> k) | (b << (m-k))) & ((1 << m)-1) for k in range(m)}
        full = [len(shifts(b)) == m for b in range(1 << m)]
        for b in range(1 << m):
            if (b & 1) != ((b >> (m//2)) & 1):
                assert full[b]
            assert full[b] or full[b ^ 1]
        print(f"{m} slots, {sum(full)} full-period masks")
    # Exact fit after averaging the other slots and modulating the
    # baseline character. Two rows per segment, m=4, t=1.
    m = 4
    masks = np.arange(1 << 16)
    period = np.array([len(shifts(b)) == m for b in range(16)])
    rows = (masks[:, None] >> (4*np.arange(4))) & 15
    low = np.all(period[rows].reshape(-1, 2, 2).sum(axis=2) <= 1, axis=1)
    delta = (rows & 1) ^ ((rows >> 2) & 1)
    assert delta[low].sum(axis=1).max() == 2
    assert (rows[low] & 1).sum(axis=1).max() == 4
    print(f"{sum(low)} low pairs, max degree before modulation 4, after 2")


def graph_moments():
    # Degree two squares. Only path cuts of size at most four can
    # enter the moment matrix. Enumerate these via first-path changes.
    n = 24
    first = list(range(n))
    rng = np.random.default_rng(20261220)
    cuts = []
    for width in range(5):
        for edge_set in combinations(range(n-1), width):
            changes = set(edge_set)
            active = False
            shore = set()
            for i in range(n):
                active ^= (i-1 in changes)
                if active:
                    shore.add(i)
            if len(shore) > n//2:
                shore = set(first) - shore
            cuts.append((shore, edge_set))
    for _ in range(100):
        second = list(rng.permutation(n))
        if all(len(a) < n//4 or len(e)+len(boundary(second, a)) > 4
               for a, e in cuts):
            break
    else:
        raise AssertionError("no balanced expansion control")
    table = {}
    for a, edges in cuts:
        both = list(edges)+[i+n-1 for i in boundary(second, a)]
        if len(both) <= 4:
            assert len(a) < n//4
            key = sum(1 << i for i in both)
            table[key] = -1 if 0 in a else 1
    # Compare the moment matrix with disjoint signed blocks.
    edges = range(2*n-2)
    masks = [sum(1 << i for i in s) for k in range(3) for s in combinations(edges, k)]
    moment = np.array([[table.get(a ^ b, 0) for b in masks] for a in masks],
                      dtype=np.int8)
    unused, classes = np.ones(len(masks), dtype=bool), 0
    while np.any(unused):
        i = np.argmax(unused)
        row = moment[i]
        support = (row != 0)
        assert support[i] and np.all(unused[support])
        assert np.array_equal(moment[support], row[support, None]*row[None, :])
        unused[support] = False
        classes += 1
    val = -1
    for v in first:
        inc = boundary(first, [v])+[i+n-1 for i in boundary(second, [v])]
        key = sum(1 << i for i in inc)
        val += (1-(-1 if v == 0 else 1)*table[key])//2
    assert val == -1
    print(f"{len(cuts)} small path cuts, {len(masks)} moments, {classes} classes, nΛ(F)={val}")


if __name__ == "__main__":
    all_cuts()
    periods()
    graph_moments()
