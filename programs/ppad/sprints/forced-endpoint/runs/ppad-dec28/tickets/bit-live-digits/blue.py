"""Blue endpoint tests with complete sorted records. No mutable tables."""
from itertools import product
from arms import m, q, t, b, r, gate, xor, both, copy, delta, labels
from adverse import apply


off = (8, 40)
on = (16, 48)
nor = lambda x, y: 1 - (x | y)
nothing = lambda x, y: 0
value = lambda x, y: y
special = {q, t, b, r} | {s+a for s in off+on for a in range(4)}


def table(pairs, types, modes, disabled):
    S = [gate(*on, nor)] * m
    P = [gate(*off, both)] * m
    for d, i in disabled:
        (S, P)[d][i] = gate(*off, nothing)
    S[t] = P[t] = gate(t, q, copy)
    S[r], P[r] = gate(r, t, both), gate(r, t, copy)
    S[q] = gate(t, q, lambda a, c: a & (1-c))
    P[q] = gate(t, b, both)
    S[b] = gate(t, q, lambda a, c: (1-a) | c)
    P[b] = gate(t, q, nothing)
    for base in off+on:
        functions = (nothing, value, xor, xor) if base in off else (copy, xor, value, value)
        for a, fun in enumerate(functions):
            S[base+a] = P[base+a] = gate(t, r, fun)
    for (i, j), rev, mode in zip(pairs, types, modes):
        assert (0, i) not in disabled and (1, j) not in disabled
        if rev:
            assert (1, i) not in disabled
            P[i] = gate(*on, both)
            A, B = off[1-j//32], off[1-i//32]+mode
        else:
            A, B = on[1-j//32]+mode, on[1-i//32]
        S[i], P[j] = gate(j, A, nor), gate(i, B, both)
    return S, P


def fixed(pairs, types, h, u):
    # Forced tail apart from the path coordinates and each j. The copied
    # helper equations depend only on the common tag and witness.
    base = (h << t) | (u << r)
    for a in off:
        base |= (u*2 + (h ^ u)*12) << a
    for a in on:
        base |= (h + (h ^ u)*2 + u*12) << a
    for (i, j), rev in zip(pairs, types):
        base |= (h & rev) << i
    return base


def graph(S, P, pairs, types, disabled):
    assert apply(P, 0) == 0
    varying = [q, b, *(j for i, j in pairs)]
    assert len(set(varying)) == len(varying)
    # Verify that enumerating these tails suffices. At every mutual edge
    # t,r agree and r <= t. Both copies of every helper must then equal
    # its value on (t,r); all other P outputs except the j's are forced
    # by helpers, constants or t,r. Check those rows for every t,r.
    core = special - {q, b}
    fixed_mask = ((1 << m)-1) ^ sum(1 << j for j in varying)
    core_mask = sum(1 << j for j in core)
    for i in range(m):
        if fixed_mask >> i & 1:
            assert set(P[i][:2]) <= core or i == t
        if i in core:
            assert set(S[i][:2]) <= {t, r} or i == t
    assert S[t] == P[t] == gate(t, q, copy)
    assert S[r] == gate(r, t, both) and P[r] == gate(r, t, copy)
    edges = set()
    for h, u in ((0, 0), (1, 0), (1, 1)):
        z = fixed(pairs, types, h, u)
        assert apply(S, z) & core_mask == z & core_mask
        assert apply(P, z) & fixed_mask == z
        for bits in product((0, 1), repeat=len(varying)):
            x = z | sum(a << j for j, a in zip(varying, bits))
            y = apply(S, x)
            if apply(P, y) == x:
                edges.add((x, y))
    return edges


def test(pairs, types, disabled):
    idle = table(pairs, types, [0]*len(pairs), disabled)
    head = (1 << b) | sum(1 << i for i in range(m)
                           if i not in special and (0, i) not in disabled)
    graphs = {}
    changed = toggled = 0
    for modes in product(range(4), repeat=len(pairs)):
        maps = table(pairs, types, modes, disabled)
        expected = {(d, ij[d], 1-ij[1-d]//32, a)
                    for ij, d, s in zip(pairs, types, modes)
                    for a in (0, 1) if s >> a & 1}
        assert delta(idle, maps) == expected
        found = graph(*maps, pairs, types, disabled)
        model = {(0, head)}
        for u in (0, 1):
            if all(s == 0 or int(s > 1) == u for s in modes):
                z = fixed(pairs, types, 1, u)
                model.update(((z, z | (1 << q)), (z | (1 << q), z | (1 << b))))
        assert found == model
        assert all(v & 1 == 0 for v in
                   ({x for x, y in found} ^ {y for x, y in found}))
        graphs[modes] = found
        for a, v in enumerate(modes):
            if v != 3:
                continue
            other = modes[:a]+(1,)+modes[a+1:]
            assert len(delta(maps, table(pairs, types, other, disabled))) == 1
            if len(found) != len(graphs[other]):
                toggled += 1
            changed += 1
    return len(graphs), sum(map(len, graphs.values())), changed, toggled


if __name__ == '__main__':
    results = [test([], [], set())]
    halves = list(product((0, 1), repeat=2))
    for a in range(4):
        pairs = labels([halves[(a+i) % 4] for i in range(3)])
        for types in product((0, 1), repeat=3):
            results.append(test(pairs, types, set()))
            disabled = {(0, j) for i, j in pairs} | {(0, 31), (1, 30)}
            disabled.update((1, i) for (i, j), rev in zip(pairs, types) if not rev)
            results.append(test(pairs, types, disabled))
    print('blue prints, edges, single-digit comparisons, path toggles:',
          *map(sum, zip(*results)))
