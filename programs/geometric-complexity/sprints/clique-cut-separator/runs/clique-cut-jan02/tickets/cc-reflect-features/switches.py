"""Checks for the paired switch restriction, with a symmetric triple."""
from collections import Counter
from itertools import combinations, product

from overlap import PIN, bundle, colors, edges, key, loss, network, pool


def sparse(r, v, pairs):
    masks = Counter()
    for pair in pairs:
        masks.update(bundle(pair, v))
    return Counter(edges(masks, r))


def changed_coordinates():
    # Compare actual bundle arrays, including fillers and the pin.
    r = 5
    v = list(range(2*r-1))
    delta = sparse(r, v, [(0, 2), (1, 3)])
    delta.subtract(sparse(r, v, [(0, 1), (2, 3)]))
    want = 2*r*(r-1)*(len(v)-3)
    assert {e: c for e, c in delta.items() if c} == {
        (0, 2): want, (1, 3): want, (0, 1): -want, (2, 3): -want}


def scaffold(m, h):
    u = m*(h+h+int(h % 2 == 0))
    left = network(m, h, [0]*(m*h))[1]
    right = network(m, h, [1]*(m*h))[1]
    constants = left & right
    switches = []
    for j in range(m*h):
        bits = [0]*(m*h)
        bits[j] = 1
        changed = left ^ network(m, h, bits)[1]
        assert len(changed) == 2
        for e in sorted(changed):
            a, b = e
            constants |= {key(a, u), key(u+1, b)}
            switches.append((u, u+1, j, int(e in right)))
            u += 2
    assert u == m*(6*h+int(h % 2 == 0))
    fixed = {(2*i, 2*i+1) for i in range(u)}
    fixed |= {(2*i+s, 2*j+s) for i, j in constants for s in (0, 1)}
    r = u+2
    dummy = set(range(2*u, 2*u+3))
    return r, fixed, switches, dummy


def build(scaf, bits):
    r, fixed, switches, _ = scaf
    q = 2*r-1
    base = 1 << (128*r**4).bit_length()
    tri = base**(len(switches)+1)
    huge = tri*base
    weights = Counter({e: 2 for e in fixed})
    deg = Counter()
    for k, (i, j, owner, active) in enumerate(switches):
        if bits[owner] == active:
            a, b = (2*i, 2*j), (2*i+1, 2*j+1)
        else:
            a, b = (2*i, 2*i+1), (2*j, 2*j+1)
        weights[a] += base**(k+1)
        weights[b] += base**(k+1)
    for (i, j), c in weights.items():
        deg[i] += c
        deg[j] += c
    assert max(weights.values()) < tri and max(deg.values()) < tri
    chosen = colors(list(range(q)), weights)
    return weights, deg, chosen, tri, huge


def assembled(scaf, result):
    r, _, _, dummy = scaf
    weights, deg, chosen, tri, huge = result
    q = 2*r-1
    v = list(range(q))
    # Evaluate the full decoded array by the closed formulas.
    total = sum(weights.values())
    L = r*(r-1)
    y = Counter(edges({(): -1, (PIN,): 3+huge, key(*dummy): tri,
                       **{(PIN, i): huge for i in v}}, r))
    for i, j in combinations(v, 2):
        y[i, j] += 2*L*((q-3)*weights[i, j]+deg[i]+deg[j])
    for i in v:
        y[PIN, i] += 2*L*deg[i]
        v0 = 2*(r-1)*(r-3)
        v1 = (r-1)*(2*(r-2)+(2*q-3)*(r-3))
        for f in range(2*r, 3*r):
            y[i, f] += v0*(total-deg[i])+v1*deg[i]
    for f in range(2*r, 3*r):
        y[PIN, f] += 4*(r-1)*(r-2)*total
    for a, b in combinations(range(2*r, 3*r), 2):
        y[a, b] += ((r-1)*(r-2)+3*(r-2)*(r-3)+(2*q-3)*(r-3)*(r-4))*total
    assert min(y.values()) >= 0
    for i, j in combinations(dummy, 2):
        assert all(y[key(i, t)] == y[key(j, t)] for t in pool(r) if t not in (i, j))
    if chosen is not None:
        chosen = (chosen - dummy) | {PIN}
        assert loss(y, r, chosen) > 0
        assert loss(y, r, chosen | dummy) > 0
        for j in (1, 2):
            assert loss(y, r, chosen | set(sorted(dummy)[:j])) == -L*L
    return y


def check(h):
    m = 3
    scaf = scaffold(m, h)
    r, _, switches, _ = scaf
    n = h*m
    init = (0,)*n
    base = build(scaf, init)
    y0 = assembled(scaf, base)
    used = set()
    odd = even = 0
    for bits in product(range(2), repeat=n):
        data = build(scaf, bits)
        assert data[1] == base[1]
        expected = network(m, h, bits)[0]
        assert (data[2] is None) == bool(expected)
        odd += expected
        even += 1-expected
        if data[2] is not None:
            for j in range(m):
                a, b = 2*j, 2*((j+1) % m)
                assert ((a in data[2]) != (b in data[2])) == all(bits[h*j:h*(j+1)])
        if sum(bits) == 1:
            z = assembled(scaf, data)
            diff = [e for e in z if z[e] != y0[e]]
            touched = {i for e in diff for i in e}
            assert len(diff) == len(touched) == 8
            assert not used & touched
            used |= touched
            assert touched == {2*p+a for i, j, k, _ in switches if bits[k]
                               for p in (i, j) for a in (0, 1)}
    assembled(scaf, build(scaf, (1,)*n))
    print("h, r, genuine, forbidden, disjoint varying rows", h, r, odd, even, len(used))


if __name__ == "__main__":
    changed_coordinates()
    for height in (2, 3):
        check(height)
