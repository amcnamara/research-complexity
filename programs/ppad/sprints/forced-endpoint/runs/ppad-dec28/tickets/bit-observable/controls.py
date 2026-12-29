"""Synthetic controls for free completion, reconvergence and all gate orders."""
from itertools import product


def graph_control():
    # (colour bit and two more bits, tag, two payload bits).
    vertices = list(product(range(8), range(2), range(4)))
    src = (0, 0, 0)
    counts = [0, 0, 0]
    profiles = set()
    for b, mixed, extra, h in product(range(2), range(2), range(2), range(4)):
        edges = {0: 4 if b else 1}
        if mixed:
            edges[2] = 5
        elif extra:
            edges.update({5: 6} if b else {2: 3})
        else:
            edges.update({3: 6, 6: 3})
        reverse = {v: u for u, v in edges.items()}

        def proposals(side):
            return {(x, t, z): (x ^ 4, 1, z ^ h) if t else (side.get(x, x), 0, 0)
                    for x, t, z in vertices}

        s, p = proposals(edges), proposals(reverse)
        assert p[src] == p[s[src]] == src != s[src]
        endpoints = {x for x in vertices
                     if x != src and ((p[s[x]] == x) != (s[p[x]] == x))}
        colours = {x[0] >> 2 for x in endpoints}
        assert colours == ({0, 1} if mixed else {b})
        assert all(x[1:] == (0, 0) for x in endpoints)
        assert len(endpoints) == (3 if mixed or extra else 1)
        # These three observations are entries in the indicated local tables.
        assert (s[src][0] >> 2, s[(2, 0, 0)][0] >> 2, s[(0, 1, 0)][2]) == (b, mixed, h)
        counts[2 if mixed else b] += 1
        profiles.add((b, mixed, h))
    completions = set()
    for table in product((0, 1), repeat=4):
        values = []
        for b, y, h in sorted(profiles):
            v = b ^ (y & table[h])
            assert y or v == b
            values.append(v)
        completions.add(tuple(values))
    assert len(completions) == 16
    print("blue, red, mixed:", counts, "distinct completions:", len(completions))


def orders(gates, done=()):
    if len(done) == len(gates):
        yield done
        return
    for i, (_, *parents) in enumerate(gates):
        if i not in done and all(p < 0 or p in done for p in parents):
            yield from orders(gates, done + (i,))


def evaluate(gates, bits, frozen, overrides):
    # overrides chooses the approximate value at each gate on one row.
    # Independent choices even allow equal subcircuits to get different values.
    values = {-1-i: b for i, b in enumerate(bits)}
    for i, (op, *parents) in enumerate(gates):
        args = [values[p] for p in parents]
        value = {"or": max(args), "and": min(args), "not": 1-args[0]}[op]
        values[i] = (overrides >> i) & 1 if i in frozen else value
    return values


def check_traces(gates, bits, leaf=None):
    total = changing = 0
    exact = evaluate(gates, bits, (), 0)
    out = len(gates)-1
    for order in orders(gates):
        for overrides in range(1 << len(gates)):
            prev = exact
            path = [exact[out]]
            for k, i in enumerate(order, 1):
                now = evaluate(gates, bits, order[:k], overrides)
                # A root flip needs a defect at this physical gate.
                if prev[out] != now[out]:
                    assert prev[i] != now[i]
                if leaf is not None and prev[leaf] != now[leaf]:
                    assert prev[out] != now[out]
                path.append(now[out])
                prev = now
            total += 1
            changing += int(len(set(path)) == 2)
            for target in (0, 1):
                hit = path[-1] == target or any(
                    u == target != v for u, v in zip(path, path[1:]))
                if path[0] == target or (leaf is not None and prev[leaf] != exact[leaf]):
                    assert hit
            assert sum(u-v for u, v in zip(path, path[1:])) == exact[out] - prev[out]
    return total, changing


def traces():
    # Shared predicate H = a AND c, root = (H AND b) OR ((NOT H) AND b).
    diamond = [("and", -1, -2), ("and", 0, -3), ("not", 0),
               ("and", 2, -3), ("or", 1, 3)]
    # Leaf 1 has a predecessor. Leaf 2 can be interleaved with either of them.
    # The output is XOR of the two disjoint subcircuits.
    xor_tree = [("and", -1, -2), ("not", 0), ("or", -1, -3),
                ("or", 1, 2), ("and", 1, 2), ("not", 4), ("and", 3, 5)]
    for name, gates, leaf in [("diamond", diamond, None), ("xor", xor_tree, 1)]:
        total = changing = 0
        for bits in product((0, 1), repeat=3):
            exact = evaluate(gates, bits, (), 0)
            if leaf is None:
                assert exact[4] == bits[2]
            else:
                assert exact[6] == exact[1] ^ exact[2]
            n, m = check_traces(gates, bits, leaf)
            total += n
            changing += m
        print(name, "orders:", len(list(orders(gates))), "traces:", total, "with flips:", changing)


if __name__ == "__main__":
    graph_control()
    traces()
