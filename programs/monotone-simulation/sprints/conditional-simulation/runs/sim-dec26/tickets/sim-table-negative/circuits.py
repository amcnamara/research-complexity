"""Finite checks of (1), (2), (7). Python 3, standard library."""
from itertools import combinations, product
from math import comb


def subsets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


class Wires:
    """One truth table per wire, one bit per old input, ignoring zero-cost wires."""

    def __init__(self, r):
        self.full = (1 << (1 << r)) - 1
        self.gates = 0
        self.data = [sum(1 << x for x in range(1 << r) if x >> i & 1)
                     for i in range(r)]

    def both(self, x, y):
        self.gates += 1
        return x & y

    def either(self, x, y):
        self.gates += 1
        return x | y

    def at_least(self, xs, k):
        a = [self.full] + [0] * k
        for x in xs:
            for j in range(k, 0, -1):
                a[j] = self.either(a[j], self.both(a[j - 1], x))
        return a[k]


def controls():
    # f is the OR of a few a-element minterms. A block contains b possible
    # positions. There is one base one and 4r optional zero spare positions.
    # In the endpoint version the circuit can err below the high weight.
    # In the band version it can err below the low weight.
    copies = rows = low = 0
    leaked_negative = lost_reserve = lost_test = lost_guard = False
    for r, b, a, target in [(3, 3, 1, [1, 4]), (3, 3, 2, [3, 6]),
                            (3, 2, 2, [3, 6]),
                            (3, 5, 2, [3, 5, 6])]:
        f = lambda x: any(x & y == y for y in target)
        slots = list(product(range(b), repeat=r))
        positions = [[i * b + j for j in range(b)] for i in range(r)]
        first = r * b
        base = first + 4 * r
        n = base + 1
        w = a + 1
        # Each term uses every present edge, and two negative labels.
        # They depend on the *revealed* positions, including positive reads.
        terms = {}
        for x in target:
            present = [i for i in range(r) if x >> i & 1]
            missing = [i for i in range(r) if i not in present]
            for active in product(range(b), repeat=a):
                y = (base,) + tuple(positions[i][j] for i, j in zip(present, active))
                key = sum((i + 3) * (e + 1) for i, e in enumerate(y))
                t = (positions[missing[key % len(missing)]][(key + 1) % b],
                     first + key % (4 * r))
                assert set(y).isdisjoint(t)
                terms[y] = t
        # One request in the data sets, one in the spare pool. Use the
        # separate counts allowed in (2), or h=1 for three slots.
        h = min(r, 4 // b)
        masks = sum((subsets(r, j) for j in range(h + 1)), [])
        reserves = [{first + (i + j) % (4 * r) for j in range(r)}
                    for i in range(4 * r)]
        assert all(sum(e in z for z in reserves) == r for e in range(first, base))
        for g in range(r - a + 1):
            for endpoint in (False, True):
                bad_below = w + g if endpoint else w
                win = [0] * (1 << r)
                draws = 0
                common = Wires(r)
                combined = 0
                copies_start = copies
                for u in slots:
                    live = [positions[i][u[i]] for i in range(r)]
                    # Cyclic reserves have the same one-point marginals.
                    for reserve in (reserves if endpoint else [set()]):
                        draws += 1
                        draw = 0
                        for mask in masks:
                            wire = Wires(r)
                            p, neg = [0] * n, [wire.full] * n
                            p[base], neg[base] = wire.full, 0
                            for e in reserve:
                                neg[e] = 0
                            active_wires = []
                            for i, e in enumerate(live):
                                if not (mask >> i & 1):
                                    p[e], neg[e] = wire.data[i], 0
                                    active_wires.append(p[e])
                            # Positive and negative branches of one signed DAG.
                            out = 0
                            for y, t in terms.items():
                                term = wire.full
                                for e in y:
                                    term = wire.both(term, p[e])
                                for e in t:
                                    term = wire.both(term, neg[e])
                                out = wire.either(out, term)
                            for e in range(n):
                                out = wire.either(out, wire.both(p[e], neg[e]))
                            # A repeated read in an unrestricted positive port.
                            shared = wire.either(p[0], p[0])
                            out = wire.either(out, wire.both(shared, neg[0]))
                            out = wire.either(out, wire.at_least(neg, n - bad_below + 1))
                            source_price = wire.gates
                            guard = wire.full
                            if not endpoint:
                                guard = wire.at_least(active_wires, a)
                                for x in range(1 << r):
                                    if not f(x) and out >> x & 1:
                                        lost_guard = True
                                out = wire.both(out, guard)
                            # Here a<r so the final AND also fits the 2r² total.
                            assert wire.gates <= source_price + 2 * r * r
                            draw = common.either(draw, out)
                            copies += 1
                            for x in range(1 << r):
                                rows += 1
                                yes = bool(out >> x & 1)
                                if x.bit_count() <= a + g and not f(x):
                                    assert not yes
                                    # If all live negatives were one, the
                                    # contradicting shared port alone could fire.
                                    if shared >> x & 1 and guard >> x & 1:
                                        leaked_negative = True
                                    if endpoint and sum(z >> x & 1 for z in neg) + r > n - bad_below:
                                        lost_reserve = True
                                    if not endpoint and x.bit_count() >= a and mask & x:
                                        if sum(z >> x & 1 for z in neg) > n - bad_below:
                                            lost_test = True
                            for x in target:
                                y = (base,) + tuple(e for i, e in enumerate(live) if x >> i & 1)
                                t = terms[y]
                                conflict = sum(1 << i for i, e in enumerate(live) if e in t)
                                assert conflict & x == 0
                                if mask == conflict and reserve.isdisjoint(t):
                                    assert out >> x & 1
                        combined = common.either(combined, draw)
                        for x in target:
                            win[x] += draw >> x & 1
                            low += 1
                assert copies - copies_start == draws * sum(comb(r, j) for j in range(h + 1))
                assert all(4 * win[x] >= draws for x in target)
                assert (1 << r) * 3 ** (4 * (r + 1)) < 4 ** (4 * (r + 1))
                for x in range(1 << r):
                    if x.bit_count() <= a + g:
                        assert bool(combined >> x & 1) == f(x)
    assert leaked_negative and lost_reserve and lost_test and lost_guard
    print("binary copies, input rows, low cases", copies, rows, low)
    print("false positives from leaking a negative, losing reserve, testing original weight, no guard")


def conditional_count():
    count = 0
    for r, b in [(3, 4), (4, 3), (5, 3)]:
        for x in range(1, (1 << r) - 1):
            present = [i for i in range(r) if x >> i & 1]
            absent = [i for i in range(r) if i not in present]
            for h in range(r + 1):
                eligible = kept = hits = mass = 0
                for u in product(range(b), repeat=r):
                    y = sum((i + 2) * (u[i] + 1) for i in present)
                    requests = {i: {j for j in range(b) if (j + y + 2 * i) % 5 < y % 4}
                                for i in absent}
                    size = sum(map(len, requests.values()))
                    if 2 * size <= b * (h + 1):
                        eligible += 1
                        m = sum(u[i] in requests[i] for i in absent)
                        kept += int(m <= h)
                        hits += m
                        mass += size
                    count += 1
                assert b * hits == mass and eligible <= 2 * kept
            # One revealed high address identifies all absent ones if the
            # same random lane is shared. A one-negative term then blocks it.
            i, j = present[0], absent[0]
            assert all(u[i] == u[j] for u in [(z,) * r for z in range(b)])
            assert sum(u[i] == u[j] for u in product(range(b), repeat=r)) == b ** (r - 1)
    print("conditional placement rows", count)


if __name__ == "__main__":
    controls()
    conditional_count()
