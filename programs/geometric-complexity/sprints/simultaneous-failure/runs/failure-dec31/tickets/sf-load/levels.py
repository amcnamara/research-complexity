"""Check nested sets and moving unit windows on finite control histories."""
from fractions import Fraction
from itertools import product
from math import prod


def main():
    tests = cuts = integrals = 0
    histories = list(product(range(4), repeat=3))
    cells = list(product(range(3), range(4)))

    def cells_at(path, time, matching):
        prefix = (1 << (time + 1)) - 1
        flip = 0 if matching else 1 << time
        return {c for c in cells if (path[c[0]] ^ c[1]) & prefix == flip}

    for reverse, offset, mode in product(range(2), range(4), range(3)):
        order = histories[offset:] + histories[:offset]
        if reverse:
            order.reverse()
        layers = {}
        budget = 0
        last = dict.fromkeys(cells, 0)
        data = []
        # Events are synthetic tests of the scalar inequalities alone.
        for v, path in enumerate(order):
            time = (sum(path) + mode + v) % 2
            matched = cells_at(path, time, True)
            opposite = cells_at(path, time, False)
            amount = {c: 1 + (sum(c) + v + mode) % 4 for c in opposite}
            # Arbitrary feasible costs, including nonminimal ones.
            budget += 1 + v % 4
            budget = max(budget, max(last[c] + a for c, a in amount.items()))
            for c in matched:
                last[c] = budget
            for z in range(1, budget + 1):
                live = frozenset(c for c in cells if last[c] < z)
                chain = layers.setdefault(z, [])
                assert not chain or live <= chain[-1]
                assert live.isdisjoint(matched)
                chain.append(live)
                cuts += 1
            window = range(max(1, budget - 3), budget + 1)
            for c, a in amount.items():
                assert a <= sum(c in layers[z][-1] for z in window)
            value = Fraction(sum(amount.values()), 4 * 2 ** (1 - time))
            data.append((path, time, value, window))
            tests += 1

        # For each level and path, take every cut and both possible times.
        # Check (5) of the order estimate directly and then truncate the tail.
        for path, time, value, window in data:
            contrast = {}
            for z, chain in layers.items():
                scores = [0]
                for cut in set(chain):
                    for h in range(2):
                        a, b = (cells_at(path, h, match) for match in (False, True))
                        n = 2 ** (1 - h)
                        oh, mh = Fraction(len(a & cut), n), Fraction(len(b & cut), n)
                        parent = Fraction(len((a | b) & cut), 2 * n)
                        assert oh == 2 * parent - mh
                        scores.append(oh - 48 * mh)
                contrast[z] = max(scores)
            assert value <= sum(contrast[z] for z in window) / 4
            for u in (Fraction(0), Fraction(1, 2), Fraction(5, 4), Fraction(3)):
                assert value <= u + sum(max(0, v-u) for v in contrast.values()) / 4
                integrals += 1

    # The two scale series used in the counting argument are positive and summable.
    assert prod(sum(Fraction(k, 2**k) for k in range(1, 32)) for _ in range(3)) < 8
    print("history events", tests)
    print("nested level sets", cuts)
    print("pathwise integral inequalities", integrals)


if __name__ == "__main__":
    main()
