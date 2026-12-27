"""Exhaustive finite checks of the local averaging certificate and XOR accounting."""

from itertools import combinations, product


def char(s, x):
    return 1 - 2 * ((s & x).bit_count() % 2)


def span(masks):
    out = {0}
    for s in masks:
        out |= {s ^ t for t in out}
    return frozenset(out)


def close(inputs, spaces):
    known = {0, *inputs}
    gates = []
    while True:
        old = len(known)
        for space in spaces:
            for a, b in combinations(sorted(known & space), 2):
                if a ^ b not in known:
                    gates.append((a, b))
                    known.add(a ^ b)
        if old == len(known):
            break
    assert len(gates) <= len(set().union(*spaces) - {0, *inputs})
    replay = {0, *inputs}
    for a, b in gates:
        assert a in replay and b in replay
        replay.add(a ^ b)
    assert replay == known
    return known


def verify_local():
    words = range(8)
    spaces = {span(v) for v in product(words, repeat=3)}
    assert len(spaces) == 16
    checked = set()
    families = 0
    forced = 0
    for size in range(4):
        for family in combinations(spaces, size):
            for inputs in [(1, 2, 4), (1, 2, 4, 7), (1, 2, 3, 4, 4, 0)]:
                known = frozenset(close(inputs, family))
                families += 1
                # Numerators of a signed functional on all words.
                c = [sum(char(t, x) for t in known) for x in words]
                assert sum(c) == 8
                for s in words:
                    mass = sum(c[x] for x in words if char(s, x) == -1)
                    assert mass == (0 if s in known else 4)
                    forced += int(s not in known)
                for space in family:
                    if (known, space) in checked:
                        continue
                    checked.add((known, space))
                    assert span(known & space) == known & space
                    kernel = [x for x in words if all(char(t, x) == 1 for t in known & space)]
                    # Every local atom, hence every nonnegative local function.
                    atoms = {(tuple(char(t, x) for t in space)) for x in words}
                    for atom in atoms:
                        cells = [x for x in words if tuple(char(t, x) for t in space) == atom]
                        assert sum(c[x] for x in cells) * len(kernel) == 8 * len(set(cells) & set(kernel))
    print(f"families={families}, local tests={len(checked)}, excluded single outputs={forced}")


def verify_convolution():
    words = range(4)
    # Arbitrary nonnegative indicators of subsets, including noncharacters.
    funcs = [tuple((k >> x) & 1 for x in words) for k in range(16)]
    for u, v in product(funcs, repeat=2):
        w = [sum(u[x] * v[x ^ z] for x in words) for z in words]
        for a in words:
            def coeff(f):
                return sum(f[x] * char(a, x) for x in words)
            assert coeff(w) == coeff(u) * coeff(v)
    print("256 correlations, all four masks checked")


def verify_circuit(n, gates, outputs):
    masks = [1 << i for i in range(n)]
    for a, b in gates:
        masks.append(masks[a] ^ masks[b])
    demand = [outputs.count(i) for i in range(len(masks))]
    for j in reversed(range(len(gates))):
        a, b = gates[j]
        demand[a] += demand[n+j]
        demand[b] += demand[n+j]
    scale = max([1] + demand[:n])
    terms = []
    for i in range(n):
        if scale > demand[i]:
            for bit in (0, 1):
                terms.append((scale - demand[i], (i,), (bit,)))
    for j, pair in enumerate(gates):
        for state in product((0, 1), repeat=2):
            terms.append((2*demand[n+j], pair, state))
    assert len(terms) <= 2*n + 4*len(gates)
    words = range(1 << n)
    traces = [[(1 - char(s, x)) // 2 for s in masks] for x in words]

    def row(trace, idx, state):
        return int(all(trace[i] == b for i, b in zip(idx, state)))

    for x, y in product(words, repeat=2):
        v = sum(c * row(traces[x], pair, state) *
                row(traces[y], pair, tuple(1-b for b in state)) for c, pair, state in terms)
        target = scale * (x ^ y).bit_count() - sum(traces[x][i] ^ traces[y][i] for i in outputs)
        assert v == target >= 0
        if x == y:
            assert v == 0
    for trace in traces:
        permuted = [(c, idx, tuple(trace[i] ^ b for i, b in zip(idx, state)))
                    for c, idx, state in terms]
        assert sorted(permuted) == sorted(terms)
    print(f"N={n}, outputs={[masks[i] for i in outputs]}, T={scale}, terms={len(terms)}")


if __name__ == "__main__":
    verify_local()
    verify_convolution()
    prefix = [(0, 1), (4, 2), (5, 3)]
    verify_circuit(4, prefix, [6])
    verify_circuit(4, prefix, [4, 5, 6, 6])
    verify_circuit(4, [(0, 1), (0, 2), (4, 5), (6, 3)], [7])
    verify_circuit(4, [], [1, 2, 2])
