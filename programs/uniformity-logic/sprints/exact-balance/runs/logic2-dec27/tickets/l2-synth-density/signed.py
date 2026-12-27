"""Finite stress tests of the two signs and backwards choice in oracle.md."""
from itertools import combinations, product


def term(p=(), n=()):
    assert set(p).isdisjoint(n)
    return frozenset(p), frozenset(n)


def value(row, ones):
    return any(p <= ones and n.isdisjoint(ones) for p, n in row)


def options(row, zero):
    return [(p, n) for p, n in row if p.isdisjoint(zero)]


def support(path, zero):
    p, n = path
    return (p | n) - zero


def blocker(live, zero, b):
    # These examples have either a small explicit hit or b+1 disjoint supports.
    pool = set()
    used = 0
    for path in live:
        free = support(path, zero)
        if not free:
            return None
        if free.isdisjoint(pool):
            used += 1
            pool.update(free)
            if used > b:
                return None
    if len(pool) <= b:
        return pool
    # The exhaustive check uses only three positions.
    assert len(pool) <= 3
    for choice in combinations(sorted(pool), b):
        if all(not support(t, zero).isdisjoint(choice) for t in live):
            return set(choice)
    return None


def settle(rows, zero, b, width):
    initial = len(zero)
    zero = set(zero)
    while True:
        for row in rows:
            live = options(row, zero)
            if not live:
                continue
            hit = blocker(live, zero, b)
            if hit is not None:
                assert hit and hit.isdisjoint(zero)
                zero.update(hit)
                break
        else:
            assert len(zero)-initial <= len(rows)*width*b
            return zero, tuple(bool(options(row, zero)) for row in rows)


def small():
    base = set(range(3))
    sets = [set(s) for j in range(4) for s in combinations(sorted(base), j)]
    terms = [term(p, n) for p, n in product(sets, repeat=2) if p.isdisjoint(n)]
    trials = 0
    for count in range(3):
        for row in combinations(terms, count):
            for start, b in product(sets, range(4)):
                z, (answer,) = settle([row], start, b, 3)
                for avoid in sets:
                    if len(avoid) <= b:
                        assert any(support(t, z).isdisjoint(avoid)
                                   for t in options(row, z)) == answer
                        trials += 1
    # A live row remains live after hitting its negative position first.
    r = [term((1,), (0,))]
    assert value(r, {1}) and options(r, {0})
    assert not value(r, {0, 1})
    assert settle([r], {0}, 1, 2)[1] == (False,)
    return trials


def example(k, offset):
    # Two levels. Column i can see any column at the preceding level.
    # Addresses in different blocks are represented by the pair (i, index).
    q, width = 5, 2
    f = 2*k*k
    budget = []
    for _ in range(2):
        budget.insert(0, f+1+q*width+sum(q*width*(b+1) for b in budget))
    size = 2*(f+3+sum(q*width*b for b in budget))
    blocks = range(1, k+1)

    def form(previous, level):
        shift = (offset + 3*level + sum((i+1)*sum(row)
                 for i, row in enumerate(previous))) % (size-6)
        a, b, c, d = range(shift, shift+4)
        return [
            [term((a,), (b,))],
            [term((), (b, c)), term((a,), (d,))],
            [term((u,), ((u+1) % size,)) for u in range(0, size, 2)],
            [term((u,)) for u in range(size)],
            [term((d,), (a,)), term((b,), (c,))],
        ]

    fixed = set()
    common = []
    history = []
    for level, bound in enumerate(budget):
        rows = form(common, level)
        # Each position is the OR over blocks at that offset. With at most
        # one nonempty block these are tests on just that block, of either sign.
        empty = tuple(value(row, set()) for row in rows)
        old = set(fixed)
        fixed, bits = settle(rows, fixed, bound, width)
        assert old <= fixed and not empty[3] and bits[3]
        common = [empty] + [bits]*k
        history.append((rows, fixed, common))

    def run(query):
        trace, answers = set(), set()
        for advice in range(k):
            out = []
            for j in blocks:
                index = (offset+17*j+31*advice+sum(common[j])) % size
                trace.add((j, index))
                a = query(j, index)
                target = ((j+advice) % k)+1
                other = (index+1+int(a)+sum(common[0])) % size
                trace.add((target, other))
                out.append(bool(query(target, other) ^ a ^ (advice+1 == j)))
            answers.add(tuple(out))
        return trace, answers

    probes, vectors = run(lambda _i, _j: False)
    assert len(probes) <= f
    correct = {tuple(False for _ in blocks)}
    for i in blocks:
        marked = {u for h, u in probes if h == i}
        fresh = next(j for j in range(size) if j not in marked | fixed)
        ones, reserved = {fresh}, marked | {fresh}
        for level in reversed(range(2)):
            rows, z, cols = history[level]
            for row, bit in zip(rows, cols[i]):
                if bit:
                    avoid = reserved | (fixed-z)
                    assert len(avoid) <= budget[level]
                    choice = next(t for t in options(row, z)
                                  if support(t, z).isdisjoint(avoid))
                    ones.update(choice[0])
                    reserved.update(choice[0] | choice[1])
        assert ones.isdisjoint(fixed | marked)
        previous = []
        for level, (rows, z, cols) in enumerate(history):
            assert form(previous, level) == rows
            assert tuple(value(r, ones) for r in rows) == cols[i]
            assert tuple(value(r, set()) for r in rows) == cols[0]
            previous = cols
        assert run(lambda j, u: j == i and u in ones) == (probes, vectors)
        correct.add(tuple(i == j for j in blocks))
    assert len(correct) == k+1 and correct - vectors
    return len(correct)


if __name__ == "__main__":
    print("signed row checks", small())
    print("two-level extensions", sum(example(k, seed)
          for k in range(1, 5) for seed in (0, 1, 17, 22, 61, 137)))
