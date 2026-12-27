"""Direct occurrence check for the doubled lower producer. Run without -O."""
from collections import Counter
from functools import cache
from itertools import combinations, product


def bit(i):
    return 1 << i


OLD = (1 << 9) - 1
LINES = [sum(bit(3*x + (m*x+b) % 3) for x in range(3))
         for m, b in product(range(3), repeat=2)]


@cache
def fits(s):
    return tuple(line for line in LINES if not s & ~line)


def target(s):
    return s.bit_count() > 3 or (s.bit_count() >= 2 and not fits(s))


def check(one, zero, fresh):
    """Keep OR tags and both ordered children, including coincident choices."""
    assert not one & zero and not (one | zero) & ~OLD
    p = 3 - one.bit_count()
    live = OLD & ~(one | zero)
    new = ((1 << fresh) - 1) << 9
    assert 1 <= p <= live.bit_count() and not target(one)
    nodes, rows = [], []

    # Each list index is a proof. Children are ordered pairs (node, row).
    # Equal supports, and even equal expansions at tagged OR, stay separate.
    def add(op, *args):
        i = len(nodes)
        nodes.append((op, args))
        if op == "raw":
            records = [(args[0], ())]
        elif op == "zero":
            records = []
        elif op == "one":
            records = [(0, ())]
        elif op == "or":
            records = [(s, ((v, j),)) for v in args
                       for j, (s, _) in enumerate(rows[v])]
        else:
            assert op == "and"
            v, w = args
            records = [(s | t, ((v, j), (w, k)))
                       for j, (s, _) in enumerate(rows[v])
                       for k, (t, _) in enumerate(rows[w])]
        rows.append(records)
        return i

    no, yes = add("zero"), add("one")
    leaves = [yes if one & bit(i) else no if zero & bit(i)
              else add("raw", bit(i)) for i in range(9)]

    @cache
    def term(indices):
        if len(indices) == 1:
            return leaves[indices[0]]
        return add("and", term(indices[:-1]), leaves[indices[-1]])

    def join(parts):
        while len(parts) > 1:
            parts = [add("or", a, b) for a, b in zip(parts[::2], parts[1::2])] + (
                parts[-1:] if len(parts) % 2 else [])
        return parts[0]

    # At weight two the only obstructions are two values of the same point.
    alternatives = [term(c) for c in combinations(range(9), 3)]
    alternatives += [term((a, b)) for a, b in combinations(range(9), 2)
                     if a//3 == b//3]
    both = add("or", alternatives[-1], alternatives[-1])
    redundant = add("and", add("and", both, both), yes)
    lower = join(alternatives + [redundant, no])
    doubled = add("and", lower, lower)
    root = doubled
    if fresh:
        tree = join([add("raw", bit(i)) for i in range(9, 9+fresh)])
        root = add("or", doubled, tree)
    assert len(rows[doubled]) == len(rows[lower]) ** 2
    assert sum(s == sum(map(bit, (7, 8))) for s, _ in rows[lower]) >= 5

    def accept(s):
        return bool(s & new) or not fits((s & OLD) | one)

    # Every context is made exactly once by descent from a hole at the root.
    cols = [[] for _ in nodes]
    cols[root].append(0)
    for v in reversed(range(len(nodes))):
        op, args = nodes[v]
        if op not in ("or", "and"):
            continue
        for side, child in enumerate(args):
            if not rows[child]:
                continue
            if op == "or":
                cols[child].extend(cols[v])
            else:
                other = args[1-side]
                cols[child].extend(t | s for t in cols[v] for s, _ in rows[other])

    # Separately walk every completed proof and mark every occurrence once.
    # Reconstruct the outside from siblings, never by subtracting the row.
    actual = [Counter() for _ in nodes]

    def walk(v, j, exterior, full):
        s, children = rows[v][j]
        assert (s | exterior) == full
        actual[v][s, exterior] += 1
        for side, (w, k) in enumerate(children):
            t = exterior
            if len(children) == 2:
                u, a = children[1-side]
                t |= rows[u][a][0]
            walk(w, k, t, full)

    for j, (s, _) in enumerate(rows[root]):
        walk(root, j, 0, s)

    stats = Counter(cases=1, nodes=len(nodes), proofs=len(rows[root]))
    for v in range(len(nodes)):
        made = Counter()
        used = 0
        for t in cols[v]:
            if v < doubled:
                assert not t & new and (t | one).bit_count() >= 2
                bank = fits(t | one)
                assert len(bank) <= 1
                # Column tag set. Bit 9 denotes the all-rows rectangle.
                col = bit(9) if not bank else live & ~bank[0]
            else:
                # Top nodes have an empty outside. Fresh subtrees accept all.
                assert t == 0
                col = 1
            for s, _ in rows[v]:
                made[s, t] += 1
                row = (s | bit(9)) if v < doubled else int(accept(s))
                used |= row & col
                assert bool(row & col) == accept(s | t)
                stats["splices"] += 1
                stats["overlaps"] += bool(s & t)
        assert made == actual[v]
        assert used.bit_count() <= (10 if v < doubled else 1)
        stats["nonempty rectangles"] += used.bit_count()

    produced = {s for s, _ in rows[root]}
    accepted = {s for s in produced if accept(s)}
    stats["pin changes"] += sum(not s & new and bool(fits(s)) and not fits(s | one)
                                for s in produced)
    assert any(not s & new and s.bit_count() >= p for s in accepted)
    assert len(accepted) < len(produced)
    for x in range(1 << (9+fresh)):
        if x & (one | zero):
            continue
        stats["inputs"] += 1
        old = x & live
        extra = bool(x & new)
        g = target(old | one)
        h = x.bit_count() >= p
        guard = old.bit_count() >= p
        assert guard == ((old | one).bit_count() >= 3)
        lower_new = g or guard or extra
        upper_new = (g and guard) or (extra and h)
        assert lower_new == (g or extra or h)
        assert upper_new == ((g or extra) and h)
        assert upper_new == (h and ((g and guard) or extra))
        assert (upper_new or (lower_new and not h)) == (g or extra)
        assert any(not s & ~x for s in produced) == lower_new
        assert (upper_new or any(not s & ~x for s in accepted)) == (g or extra)
    if one:
        assert stats["pin changes"] > 0
    if not (one | zero):
        for i in range(9+fresh):
            witness = bit(i) if i >= 9 else bit(i) | bit(3*(i//3) + (i+1) % 3)
            assert target(witness & OLD) or witness & new
            assert not target((witness ^ bit(i)) & OLD) and not (witness ^ bit(i)) & new
    return stats


def controls():
    # Counting occurrences would assign size two to (x AND x).
    c = bit(0) | bit(0)
    a, b = bit(3), bit(7)
    assert len(fits(c)) == 3
    assert fits(c | a) and fits(c | b) and not fits(c | a | b)
    assert any(not line & a for line in fits(c))  # false acceptance for row a
    assert all(any(line & v for line in fits(c)) for v in (a, b))  # missed joint row
    # For one actual pin at label 0, the support {3,7} omits the pin.
    assert fits(a | b) and not fits(a | b | c)


if __name__ == "__main__":
    assert __debug__
    controls()
    total = Counter()
    for fixed in [(0, 0), (bit(0), bit(5)), (bit(0) | bit(3), bit(5))]:
        for extra in (0, 2):
            result = check(*fixed, extra)
            print(fixed, extra, dict(result))
            total.update(result)
    print("total", dict(total))
