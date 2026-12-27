"""Synthetic finite catalogs, graph controls and simultaneous sampling checks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random

rng = Random(12272026)
stats = Counter()


def prediction(cell, pair):
    ones = [sum(x[j] for x in cell) for j in pair]
    majority = tuple(int(2 * a > len(cell)) for a in ones)
    high = tuple(4 * min(a, len(cell) - a) >= len(cell) for a in ones)
    return majority, high


def get(x, pair):
    return tuple(x[j] for j in pair)


def history(cell, x, pairs):
    for pair in pairs:
        prediction_bits, high = prediction(cell, pair)
        truth = get(x, pair)
        yield prediction_bits, high, truth
        cell = [y for y in cell if get(y, pair) == truth]


def encode(start, pairs, x, policy):
    both, record, messages = [], {}, []
    positive = rare = 0
    for j, (pred, high, truth) in enumerate(history(start, x, pairs)):
        if all(high):
            both.append(truth[1])
            messages.append(truth[0])
            continue
        mistakes = tuple(u != v for u, v in zip(truth, pred))
        if policy is None:
            messages.append(int(any(mistakes)))
            if any(mistakes):
                positive += 1
                if any(m and not h for m, h in zip(mistakes, high)):
                    record[positive] = truth
        else:
            side = policy[j, high]
            messages.append(truth[side])
            if any(mistakes):
                if not mistakes[side]:
                    return None
                positive += 1
                if all(mistakes):
                    record[positive] = True
        rare += any(m and not h for m, h in zip(mistakes, high))
    assert 2**positive <= len(start) and 4**rare <= len(start)
    assert len(record) <= rare
    return messages, both, record


def decode(start, pairs, code, policy):
    messages, double, record = code
    stream = iter(double)
    cell = list(start)
    positive = 0
    for j, (pair, symbol) in enumerate(zip(pairs, messages)):
        pred, high = prediction(cell, pair)
        if all(high):
            word = (symbol, next(stream))
        elif policy is None:
            if symbol == 0:
                word = pred
            else:
                positive += 1
                word = record.get(positive, tuple(a ^ b for a, b in zip(pred, high)))
        else:
            side = policy[j, high]
            word = list(pred)
            if symbol != pred[side]:
                positive += 1
                word[side] ^= 1
                if positive in record:
                    word[1 - side] ^= 1
            word = tuple(word)
        cell = [y for y in cell if get(y, pair) == word]
        assert cell
    return cell


def catalogs():
    length = 14
    # Include skewed catalogs, ties, isolated errors and double errors.
    for run in range(48):
        data = set()
        mask = [rng.randrange(2) for _ in range(length)]
        for _ in range(90):
            data.add(tuple(a ^ (rng.randrange(9) < 1 + run % 4) for a in mask))
        data.add(tuple(mask))
        perm = rng.sample(range(length), length)
        direct, rest, tail = perm[:2], perm[2:-2], perm[-2:]
        pairs = list(zip(rest[::2], rest[1::2]))
        policies = []
        for x in sorted(data):
            prefix = [y for y in data if get(y, direct) == get(x, direct)]
            for index in range(2**14):
                if index == len(policies):
                    policies.append({(j, h): (h.index(True) ^ (rng.randrange(4) == 0)
                                              if any(h) else rng.randrange(2))
                                     for j in range(len(pairs))
                                     for h in ((False, False), (True, False), (False, True))})
                select = policies[index]
                if encode(prefix, pairs, x, select) is not None:
                    break
            else:
                raise AssertionError("small sample exhausted")
            for rule in (None, select):
                code = encode(prefix, pairs, x, rule)
                messages, both, record = code
                cell = decode(prefix, pairs, code, rule)
                assert [y for y in cell if get(y, tail) == get(x, tail)] == [x]
                stats["codewords"] += 1
                stats["uncertain_pairs"] += len(both)
                stats["or_records" if rule is None else "doubles"] += len(record)
        stats["catalogs"] += 1
        stats["policies"] += len(policies)
    assert min(stats[k] for k in ("uncertain_pairs", "or_records", "doubles")) > 0


def graph():
    # Two planted squares and a denser bulk. Exhaust the weight-four ball.
    edges = [(i + j, i + (j + 1) % 4) for i in (0, 4) for j in range(4)]
    edges += rng.sample(list(combinations(range(8, 19), 2)), 23)
    t = 4

    def endpoints(support):
        return frozenset(a for e in support for a in edges[e])

    patterns = Counter()
    for k in range(t + 1):
        for active in combinations(range(len(edges)), k):
            seen = endpoints(active)
            assert len(seen) <= 2*t
            possibilities = [i for i, (a, b) in enumerate(edges) if a in seen and b in seen]
            assert len(possibilities) < 8*t
            support = set(active)
            values = [i in support for i in possibilities]
            assert [i for i, bit in zip(possibilities, values) if bit] == list(active)
            patterns[seen] += 1
            stats["sparse"] += 1
    assert patterns[frozenset(range(8))] == 4
    full = set(range(len(edges)))
    ones = endpoints(full)
    guards = {next(i for i in sorted(full) if a in edges[i]) for a in ones}
    for changes in combinations(full - guards, t):
        assert endpoints(full - set(changes)) == ones
        stats["dense"] += 1
    assert stats["dense"] == comb(len(full - guards), t)


def geometric():
    # Check the truncated density sum exactly, including threshold equality.
    for i in range(257):
        z = Fraction(i, 8)
        total = 0
        for j in range(16):
            theta = Fraction(1, 2**j)
            total += min(1, (theta * z)**2) / theta
        assert total <= 4*z
        stats["scales"] += 1


def walks():
    for b in (2, 4, 8):
        grid = list(product(range(b), repeat=2))

        def moves(x, y):
            yield from [(x, y)] * 8
            for sign in (1, -1):
                for bit in (0, 1):
                    yield (x + sign*(2*y+bit)) % b, y
                    yield x, (y + sign*(2*x+bit)) % b

        rows = {a: Counter(moves(*a)) for a in grid}
        for a in grid:
            assert sum(rows[a].values()) == 16
            assert all(rows[a][z] == rows[z][a] for z in grid)
            stats["walk_rows"] += 1
        # Mass of avoiding a varying target in each of three layers.
        for _ in range(50):
            live = {v: 1 for v in grid}
            for j in range(3):
                avoid = set(rng.sample(grid, len(grid)//4))
                live = {v: sum(rows[u][v] * live[u] for u in grid if u not in avoid)
                        for v in grid}
            # lambda <= .95, so the squared norm ratio per selected layer
            # is bounded by 1-(1-.95**2)/4. Use integer arithmetic.
            assert sum(live.values())**2 * 1600**3 <= (len(grid)*16**3)**2 * 1561**3
            stats["avoidance"] += 1


if __name__ == "__main__":
    catalogs()
    graph()
    geometric()
    walks()
    print(dict(sorted(stats.items())))
