"""Exact checks for boxes.md. Run in the checkout with Python assertions on."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
from random import Random
import sys

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parents[4]))
sys.path.insert(0, str(here.parents[1] / "cc-marginal-coupling"))
from controls import block_pairs, field_size, loss, moments, table  # noqa: E402
from faces import Grid, clique, edge, g, pairs, total, trade  # noqa: E402
from coupling import check, corner  # noqa: E402


def opening():
    laws = [{frozenset(2*i + u for i, u in enumerate(word)): Q(1, 4)
             for word in product((0, 1), repeat=3) if sum(word) % 2 == p}
            for p in (0, 1)]
    h, z = moments(laws[0], 9)
    assert laws[0] != laws[1] and moments(laws[1], 9) == (h, z)
    assert min(v for v in h if v) >= Q(1, 4)
    assert min(loss(h, z, [i for i in range(9) if a >> i & 1])
               for a in range(512)) == 0
    tie, bad, free = [block_pairs(x) for x in (Q(2), Q(3, 2), Q(5, 2))]
    for weights, minimum in ((tie, 0), (free, Q(1, 16))):
        x, y, z = weights
        assert min((4*x+10*y)/4, (5*y+9*z)/4) >= Q(1, 4)
        assert min(table(weights).values()) == minimum
    for bits in (0, 1, 37, 257, 2048):
        delta = Q(1, 1 << bits)
        w = tuple((1-delta)*u + delta*v for u, v in zip(tie, bad))
        assert table(w)[5, 0] == -delta/8
        scale = lcm(*(x.denominator for x in w))
        for v in w:
            u = scale*v
            assert int(u) == u
            pair = (int(u)+(1 << 13), 1 << 13)
            assert pair[0]-pair[1] == u and pair[0].bit_length() <= field_size(5)
    assert 12345 - 12345 == 0 and 12344 - 12345 < 0


def base(r, F, M, sides):
    """Universal mask pair counts from patterns and binomials alone."""
    count = defaultdict(int)
    nonfill = set(range(3*r)) - F
    for a in range(1, 5):
        for labels in combinations(sorted(nonfill), a):
            t = set(labels)
            sizes = [(len(t & u), len(t & v)) for u, v in sides]
            if len(t & M) + sum(min(x) for x in sizes) < 1:
                continue
            if len(t & M) + sum(max(x) for x in sizes) > 2:
                continue
            for ij in combinations(sorted(t | F), 2):
                j = len(F.intersection(ij))
                if r-a >= j:
                    count[ij] += comb(len(F)-j, r-a-j)
    return dict(count)


def twin_classes(H, labels):
    seen = set()
    out = []
    for a in sorted(labels):
        if a in seen:
            continue
        C = {b for b in labels if all(H[edge(a, j)] == H[edge(b, j)]
                                      for j in labels-{a, b})}
        out.append(C)
        seen.update(C)
    return out


def partitions(r, H):
    """All data here come from the high digits. Try both pivot choices."""
    labels = set(range(3*r))
    classes = twin_classes(H, labels)
    for F in classes:
        if len(F) < r+2:
            continue
        c2, c3, c4 = [comb(len(F), r-j) for j in (2, 3, 4)]
        for a in sorted(labels-F):
            M = {a} | {u for u in labels-F-{a} if H[edge(u, a)] == c2}
            if len(M) < 2 or M not in classes:
                continue
            L = labels-F-M
            if any(H[edge(a, u)] <= c2 or (H[edge(a, u)]-c2) % c3 for u in L):
                continue
            opp = {u: (H[edge(a, u)]-c2)//c3 for u in L}
            groups = []
            for C in classes:
                if C == F or C == M:
                    continue
                if len(C) == 2 and opp[min(C)] == 1 and H[tuple(sorted(C))] > c3:
                    groups.extend({v} for v in sorted(C))
                else:
                    groups.append(C)
            matched = set()
            sides = []
            for i, j in combinations(range(len(groups)), 2):
                u, v = min(groups[i]), min(groups[j])
                generic = (opp[u]+opp[v])*c3 + opp[u]*opp[v]*c4
                if H[edge(u, v)] != generic:
                    if i in matched or j in matched:
                        break
                    matched.update((i, j))
                    sides.append((groups[i], groups[j]))
            else:
                rest = [C for i, C in enumerate(groups) if i not in matched]
                if len(rest) not in (0, 2):
                    continue
                if rest:
                    sides.append(tuple(rest))
                if base(r, F, M, sides) == H:
                    yield F, M, sides, bool(rest)


def key(sides):
    return {frozenset((frozenset(u), frozenset(v))) for u, v in sides}


def layouts():
    random = Random(14011)
    tried = missed = 0
    examples = [(4, 2, [(1, 1)]*2), (5, 2, [(1, 2), (2, 1)]),
                (5, 2, [(1, 5)]), (6, 2, [(2, 2), (1, 1), (1, 1)]),
                (7, 3, [(2, 3), (1, 2)]), (12, 9, [(5, 5), (1, 2)])]
    for r, a, counts in examples:
        for _ in range(3):
            order = list(range(3*r))
            random.shuffle(order)

            def take(j):
                return {order.pop() for _ in range(j)}

            M = take(a)
            sides = [(take(u), take(v)) for u, v in counts]
            F = set(order)
            H = base(r, F, M, sides)
            G, markers, parts, fallback = next(partitions(r, H))
            assert F == G and markers == M and key(sides) == key(parts)
            tried += 1
            missed += fallback
    assert missed > 0
    return tried, missed


def recover(grid, Y):
    r, B = grid.r, grid.B
    high = {e: (int(y)+B**14//2)//B**14 for e, y in Y.items()}
    F, M, sides, _ = next(partitions(r, high))
    assert F == set(grid.fill) and M == set(grid.markers)
    assert key(sides) == key([(grid.ends[i, 0], grid.ends[i, 1]) for i in range(grid.m)])
    assert all(high[e]*B**14 == grid.H[e] for e in Y)
    marked = {u for u in set(range(3*r))-F-M
              if any(2*(Y[edge(u, a)] - high[edge(u, a)]*B**14) > B**11 for a in M)}
    # Translate the recovered pin into the example's indexing for the checks.
    pin = [-1]*grid.m
    for (i, b), group in grid.ends.items():
        if set(group) & marked:
            assert pin[i] == -1
            pin[i] = 1-b
    return tuple(pin)


def reading(grid, Y, x):
    S = grid.cuts[x]
    r = grid.r
    return sum(v*Q(2-r*((i in S)+(j in S))+r*(r-1)*int(i in S and j in S),
                   r*(r-1)) for (i, j), v in Y.items())


def allocate(grid, Y, pin):
    """Assemble one representative. The replay has at most two free variables."""
    weights = defaultdict(Q)
    free = [i for i, b in enumerate(pin) if b < 0]
    assert len(free) <= 2

    def emit(v, names):
        assert v >= 0
        if v:
            mask = frozenset(names+grid.fill[:grid.r-len(names)])
            assert len(mask) == grid.r
            weights[mask] += v

    def lit(i, b):
        return grid.ends[i, b][0]

    # An indicator of a completion on <=2 free bits uses the opposite literals.
    for x in grid.cuts:
        if all(b == -1 or b == x[i] for i, b in enumerate(pin)):
            v = reading(grid, Y, x)
            if v < 0:
                return False
            emit(v, [lit(i, 1-x[i]) for i in free])

    start = tuple(max(b, 0) for b in pin)

    def current(*flips):
        x = tuple(b ^ int(i in flips) for i, b in enumerate(start))
        return reading(grid, Y, x) - sum(
            w*g(len(A & grid.cuts[x])) for A, w in weights.items())

    assert current() == 0
    for i, j in combinations(range(grid.m), 2):
        c = current(i, j)-current(i)-current(j)
        if c:
            if pin[i] == -1:
                i, j = j, i
            assert pin[i] != -1
            emit(abs(c), [grid.markers[0], lit(i, 1-start[i]),
                          lit(j, start[j] ^ int(c > 0))])
    for i, b in enumerate(pin):
        if b >= 0:
            emit(current(i), grid.markers[:2]+[lit(i, 1-b)])
    assert all(reading(grid, Y, x) == sum(
        v*g(len(A & S)) for A, v in weights.items()) for x, S in grid.cuts.items())
    rest = total((1, Y), (-1, grid.H), (-1, pairs(weights)))
    # Use the replay's full small base. Only a common basis needs a reserve.
    correction = grid.kernel.represent(rest)
    assert set(correction) <= set(grid.base)
    assert all(abs(v) < grid.B**13 for v in correction.values())
    assert total((1, grid.H), (1, pairs(correction)), (1, pairs(weights))) == Y
    return True


def replay():
    counts = [0, 0]

    def inspect(grid, Y, wanted):
        pin = recover(grid, Y)
        assert allocate(grid, Y, pin) == wanted
        counts[int(wanted)] += 1

    check(inspect)
    return counts


def fixed_mass():
    grid = Grid(5, [(1, 2), (2, 1)])
    B = grid.B
    diff = trade(*grid.markers[:2], *grid.fill[:2])
    count = 0
    for x in grid.cuts:
        tie = total((1, grid.H), *((B**11, grid.unit(i, 1-b)) for i, b in enumerate(x)))
        for sign in (0, -1, 1):
            Y = total((1, tie), (sign, diff))
            assert set(Y) == set(grid.H) and min(Y.values()) > 0
            assert sum(Y.values()) == sum(grid.H.values())
            assert all(sum(Y[e]-grid.H[e] for e in Y if u in e) == 0
                       for u in range(3*grid.r))
            assert reading(grid, Y, x) == sign
            assert recover(grid, Y) == x and allocate(grid, Y, x) == (sign >= 0)
            for cancel in (0, 18, 30, 2**(grid.r+3)-2):
                raw, old = corner(Y, cancel), corner(tie, cancel)
                assert sum((z ^ w).bit_count() for e, pair in old.items()
                           for z, w in zip(pair, raw[e])) == 4*abs(sign)
                assert all(u-v == Y[e] for e, (u, v) in raw.items())
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    opening()
    print("Opening controls passed", flush=True)
    print("Relabeled layouts and exceptional matchings", *layouts(), flush=True)
    print("Fixed-mass readings with cancellations", fixed_mass(), flush=True)
    print("Coupling replay rejected and covered", *replay())
