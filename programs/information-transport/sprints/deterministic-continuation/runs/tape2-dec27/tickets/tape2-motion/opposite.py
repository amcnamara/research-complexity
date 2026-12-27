"""Check the stopped exchanges on exact, small MCSP words.

Fix a prefix of 32 zeros. The machine copies a suffix of length 32,
returning to its last stored region before deciding. These fixed schedules
fit in finite control. Original data always remain on the work tape, so
a final sweep and finite control table can give the exact single verdict.
"""
from collections import defaultdict
from itertools import combinations, product

B, W = 32, 8
U, R = 4, 4


def catalogue():
    # Truth tables as 64-bit integers in increasing address order.
    full = (1 << 64) - 1
    wires = {0, full} | {sum(((i >> j) & 1) << i for i in range(64)) for j in range(6)}
    level = {frozenset(wires)}
    yes = set(wires)
    for gate in range(3):
        more = set()
        for seen in level:
            outputs = {full ^ a for a in seen}
            for a, b in combinations(seen, 2):
                outputs.update((a & b, a | b))
            yes.update(outputs)
            if gate < 2:
                more.update(seen | {v} for v in outputs - seen)
        level = more
    suffixes = {tuple((v >> i) & 1 for i in range(B, 64)) for v in yes if v % (1 << B) == 0}
    return len(yes), suffixes


def reading(x, budget):
    visits = []
    start = moves = previous = 0
    for i, bit in enumerate(x):
        # A local excursion while holding this bit. At the end of the
        # loop copy (1,bit) to the blank cell and consume the input.
        step = [(i+1, i, "back"), (i, i, "store")] if (bit and 0 < i % W < W-1) else []
        step.append((i+1, i+1, "read" if i+1 < B else "marker"))
        for position, cursor, state in step:
            moves += 1
            if moves == budget or (state != "back" and position % W == 0):
                exposed = x[cursor] if cursor < B else None
                port = (position, cursor, state, exposed)
                visits.append((start, x[start], port, moves-previous))
                start, previous = cursor, moves
                if moves == budget:
                    return port, visits, moves
    assert state == "marker"
    return port, visits, moves


def after(x):
    # First go left, then sweep the first tile repeatedly. Some cells
    # cause extra returns only on the first pass. All cells retain the
    # copied track. Test the observer after each physical movement.
    route = [B]
    for i in reversed(range(B)):
        route.append(i)
        if i % W in (1, 3, 5) and x[i]:
            route.extend((i+1, i))
    for _ in range(U):
        route.extend(range(1, W))
        route.extend(reversed(range(W-1)))
    counts = [0] * (B+1)  # edge index is its right endpoint
    histories = [[] for _ in x]
    for k, (i, j) in enumerate(zip(route, route[1:]), 1):
        assert abs(i-j) == 1
        counts[max(i, j)] += 1
        if i < B:
            histories[i].append((x[i], j))
        paid = {p for p in range(B) if min(counts[p:p+2]) >= U}
        if len(paid) >= R:
            assert k >= U * R and len(paid) <= R+1
            return route[:k+1], counts, paid, histories
    raise AssertionError("unreached return threshold")


def payment(route, counts, x, a):
    # In this schedule a visit across a tile boundary lands in the
    # initial sweep phase. Later revisits are entirely within tile 0.
    b = a+W
    low = [i for i in range(a, b+1) if counts[i] < U]
    i, j = (low[0], low[-1]) if low else (a, a)
    outside = tuple((p, x[p]) for p in range(a, b) if not i <= p < j)
    ports = []
    for p, q in zip(route, route[1:]):
        if (i <= p < j) != (i <= q < j):
            ports.append((p, q))
    if i <= route[-1] < j:
        ports.append(("stop", route[-1]))
    return (i, j, outside, tuple(ports))


def record(x, budget):
    endpoint, visits, moves = reading(x, budget)
    if budget is None:
        route, counts, paid, histories = after(x)
    codes = {}
    for visit in visits:
        a, _, (_, b, _, _), _ = visit
        extra = payment(route, counts, x, a) if budget is None else ()
        codes[(budget, endpoint, moves, visit, extra)] = (a, b)
    info = (paid, histories, len(route)) if budget is None else None
    return codes, info


def experiment(yes, budget):
    references = {}
    donors = defaultdict(set)
    for x in yes:
        codes, info = record(x, budget)
        references[x] = codes, info
        for label, (a, b) in codes.items():
            donors[label].add(x[a:b])
    mixtures = negatives = two = shifted = held = 0
    cache = dict(references)
    for x, (codes, info) in references.items():
        used = set()
        # Keep the records carrying paid cells fixed, as in the proof.
        frozen = {p//W for p in info[0]} if info else set()
        choices = [{x[a:b]} if a//W in frozen else donors[label]
                   for label, (a, b) in codes.items()]
        for parts in product(*choices):
            y = list(x)
            replaced = set()
            for piece, (a, b) in zip(parts, codes.values(), strict=True):
                if x[a:b] != piece:
                    replaced.add(a // W)
                y[a:b] = piece
            y = tuple(y)
            assert y not in used
            used.add(y)
            if y not in cache:
                cache[y] = record(y, budget)
            new_codes, observed = cache[y]
            assert new_codes == codes
            mixtures += 1
            if y in yes:
                continue
            negatives += 1
            two += len(replaced) >= 2
            if budget is None:
                paid, history, duration = info
                paid2, history2, duration2 = observed
                same = {s for s in paid if s//W not in replaced}
                assert len(same) >= R//2 and same <= paid2
                for s in same:
                    assert x[s] == y[s] and history[s] == history2[s]
                    assert len(history[s]) >= U - 1
                shifted += duration != duration2
            else:
                held += next(iter(codes))[1][2] in ("back", "store")
    assert negatives and two and (shifted if budget is None else held)
    return mixtures, negatives, two, shifted, held


def adverse(yes):
    # A legal exchange in the one tile carrying the entire payment.
    # The monitor stops on the same pass with the same endpoint. Only
    # one of four paid symbols of x is still common. The light-group
    # test prevents using this exchange to infer shared sites.
    def bits(v):
        return tuple(v >> i & 1 for i in range(B))

    x, donor = bits(3855), bits(13107)
    y = donor[:W] + x[W:]
    assert y == bits(3891) and x in yes and donor in yes and y not in yes
    labels, (old, _, _) = record(x, None)
    new, (paid, _, _) = record(y, None)
    assert labels == new and next(iter(labels)) in record(donor, None)[0]
    assert len(old) == 4 and sum(x[p] == y[p] for p in old & paid) == 1
    for word in (x, donor, y):
        route = after(word)[0]
        assert route[-20:] == [0, *range(1, 8), *range(6, -1, -1), *range(1, 6)]


def fringes():
    # Exhaust all classifications of the incident edges and all changed
    # subsets of a short tile, including a single low edge or none.
    total = 0
    for labels in product((False, True), repeat=W+1):
        low = [i for i, high in enumerate(labels) if not high]
        i, j = (low[0], low[-1]) if low else (0, 0)
        for altered in product((False, True), repeat=W):
            unpaid = {p for p, val in enumerate(altered)
                      if val and not (labels[p] and labels[p+1]) and not i <= p < j}
            assert len(unpaid) <= 2
            total += 1
    return total


if __name__ == "__main__":
    total, yes = catalogue()
    print("6 variables, up to 3 gates:", total, "tables,", len(yes), "with prefix")
    adverse(yes)
    print("Fringe tests:", fringes())
    for budget in (29, None):
        print("Read budget:", budget, "counts:", experiment(yes, budget))
