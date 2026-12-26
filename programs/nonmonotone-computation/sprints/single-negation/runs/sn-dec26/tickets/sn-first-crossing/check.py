"""Replay the prefix transformation on explicit small Boolean DAGs. No minimization."""
from collections import Counter
from itertools import combinations, product


def table(n):
    return tuple(sum((x >> i & 1) << x for x in range(1 << n)) for i in range(n))


def evaluate(raw, gates):
    """Truth vectors. Addresses 0, 1 are constants. Output is the last gate."""
    pool = [0, (1 << (1 << len(raw))) - 1, *raw]
    word = []
    for op, *ins in gates:
        a = pool[ins[0]]
        if op == "~":
            pool.append(a ^ pool[1])
            word.append(pool[-1])
        else:
            b = pool[ins[1]]
            pool.append((a & b) if op == "&" else (a | b))
    return pool[-1], word


def lift(n, gates, k, *, backward=True, sweep=True, fixed=None):
    """Compile the variable comparison, or a fixed comparison with k constants."""
    result = []
    lookup = list(range(n + 2))
    offset = n + 2 if fixed is not None else n + k + 2

    def emit(*gate):
        result.append(gate)
        return offset + len(result) - 1

    pairs = []
    for op, *ins in gates:
        args = [lookup[i] for i in ins]
        if op == "~" and len(pairs) < k:
            i = len(pairs)
            z = n + 2 + i if fixed is None else fixed[i]
            pairs.append((args[0], z))
            lookup.append(z)
        else:
            lookup.append(emit(op, *args))
    assert len(pairs) == k
    y = lookup[-1]
    if sweep:
        for a, z in reversed(pairs) if backward else pairs:
            if fixed is None:
                y = emit("|", emit("&", a, z), emit("&", emit("|", a, z), y))
            else:
                y = emit("|" if z else "&", a, y)
    assert y == offset + len(result) - 1
    return result


def increasing(t, n):
    return all(not (t & ~mask & ~(t >> (1 << i)))
               for i, mask in enumerate(RAW[n]))


RAW = [table(n) for n in range(8)]


def check(n, gates, stats):
    f, word = evaluate(RAW[n], gates)
    if not word or not increasing(f, n):
        return
    stats["sources"] += 1
    for k in range(len(word)):
        lifted = lift(n, gates, k)
        assert len(lifted) == len(gates) + 3*k
        assert sum(g[0] == "~" for g in lifted) == len(word) - k
        h, _ = evaluate(RAW[n+k], lifted)
        assert increasing(h, n+k)
        stats["lifts"] += 1
        if k == 0:
            assert h == f
            continue
        # Evaluate the true prefix directly, comparing Python tuples at each point.
        histories = [tuple(w >> x & 1 for w in word[:k]) for x in range(1 << n)]
        leaves = []
        for z in product((0, 1), repeat=k):
            fixed = lift(n, gates, k, fixed=z)
            assert len(fixed) == len(gates)
            value, _ = evaluate(RAW[n], fixed)
            assert increasing(value, n)
            leaves.append(value)
            index = sum(b << i for i, b in enumerate(z))
            for x, u in enumerate(histories):
                expected = (z > u) or (z == u and (f >> x & 1))
                assert value >> x & 1 == h >> ((index << n) + x) & 1 == expected
                stats["point checks"] += 1
        for selector in reversed(word[:k]):
            left, right = leaves[::2], leaves[1::2]
            assert all(a & ~b == 0 for a, b in zip(left, right))
            leaves = [a | (b & selector) for a, b in zip(left, right)]
        assert leaves == [f]
        if k >= 2:
            bad, _ = evaluate(RAW[n+k], lift(n, gates, k, backward=False))
            # Different tie-breaking on invalid histories is still legal.
            assert increasing(bad, n+k)
            for x, u in enumerate(histories):
                idx = sum(b << i for i, b in enumerate(u))
                assert bad >> ((idx << n) + x) & 1 == f >> x & 1
            stats["forward changes"] += bad != h
        bare, _ = evaluate(RAW[n+k], lift(n, gates, k, sweep=False))
        stats["unmasked falls"] += not increasing(bare, n+k)


def circuits(n, length, gates=()):
    if len(gates) == length:
        yield gates
        return
    old = range(n + 2 + len(gates))
    for i in old:
        yield from circuits(n, length, gates + (("~", i),))
    for i, j in combinations(old, 2):
        for op in "&|":
            yield from circuits(n, length, gates + ((op, i, j),))


if __name__ == "__main__":
    counts = Counter()
    for length in range(1, 5):
        for program in circuits(2, length):
            counts["circuits"] += 1
            check(2, program, counts)
    print(dict(counts))
    assert counts["forward changes"] and counts["unmasked falls"]
    # Rejoined uses, the second NOT reads the first, and the third reads the join.
    # The two branches compute x & ~x and ~x & ~~x, so the output is constant.
    rejoin = (("~", 2), ("~", 4), ("&", 2, 4), ("&", 4, 5), ("|", 6, 7), ("~", 8))
    assert evaluate(RAW[2], rejoin)[0] == 15
    extra = Counter()
    check(2, rejoin, extra)
    assert extra["lifts"] == 3
    print("rejoin", dict(extra))
