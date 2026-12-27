"""Exact small controls. Run with Python 3 and assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

BITS = (0, 1)
WORDS = tuple(product(BITS, repeat=2))
CENTERS = ((0, 0), (1, 1))


def distance(x, y):
    return sum(a != b for a, b in zip(x, y))


def histories(adaptive):
    """Joint masses of reply histories and inputs under a uniform word."""
    law = defaultdict(Counter)

    def visit(x, path, mass):
        if adaptive:
            gaps = [abs(2 * sum(r) - len(r)) for r in path]
            i = min(BITS, key=gaps.__getitem__)
            done = min(gaps) == 2 or sum(map(len, path)) == 8
        else:
            i = int(len(path[0]) == 2)
            done = len(path[1]) == 2
        if done:
            law[path][x] += mass
            return
        for b in BITS:
            step = F(3 if x[i] == b else 1, 4)
            updated = list(path)
            updated[i] += (b,)
            visit(x, tuple(updated), mass * step)

    for x in WORDS:
        visit(x, ((), ()), F(1, 4))
    assert sum(sum(row.values()) for row in law.values()) == 1
    return law


def harden(law):
    """Two votes with a private fair tie break, discarding all side information."""
    hard = defaultdict(Counter)
    for path, row in law.items():
        assert tuple(map(len, path)) == (2, 2)
        for sign in WORDS:
            chance = prod(F(r.count(b), 2) for b, r in zip(sign, path))
            for x, mass in row.items():
                hard[sign][x] += chance * mass
    for sign, row in hard.items():
        for x in WORDS:
            assert row[x] == F(3 ** (2 - distance(sign, x)), 4**3)
    return hard


def cost(row, y):
    return sum(mass * distance(x, y) for x, mass in row.items()) / 2


def best_code(law):
    """Optimize the report separately on each observation for each pair."""
    scores = {
        pair: sum(min(cost(row, y) for y in pair) for row in law.values())
        for pair in product(WORDS, repeat=2)
    }
    assert scores[CENTERS] == min(scores.values())
    return scores[CENTERS]


def verify_pointwise(law, target):
    """Run a fixed optimal encoder on each relabelling of each fixed input."""
    encoder = {
        obs: min(CENTERS, key=lambda y: cost(row, y)) for obs, row in law.items()
    }
    for x in WORDS:
        for i in BITS:
            err = F(0)
            for perm in permutations(BITS):
                for mask in WORDS:
                    u = tuple(x[j] ^ b for j, b in zip(perm, mask))
                    for obs, row in law.items():
                        # Multiply joint masses by four to condition on u.
                        if encoder[obs][perm.index(i)] != u[perm.index(i)]:
                            err += 4 * row[u] / 8
            assert err == target, (x, i, err)


def adaptive_check():
    """Test the full path identity, including a fixed report on timeout."""
    law = histories(True)
    counts = [F(0), F(0)]
    signed = [F(0), F(0)]
    moment = abort = F(0)
    for path, row in law.items():
        mass = sum(row.values())
        votes = tuple(2 * sum(r) - len(r) for r in path)
        if min(map(abs, votes)) < 2:
            assert sum(map(len, path)) == 8
            abort += mass
            y = CENTERS[0]
        else:
            y = CENTERS[int(votes[0] > 0)]
        err = []
        for i in BITS:
            p = sum(v for x, v in row.items() if x[i] != y[i]) / mass
            err.append(p)
            assert min(p, 1 - p) == F(1, 1 + 3 ** abs(votes[i]))
            counts[i] += mass * len(path[i])
            signed[i] += mass * abs(1 - 2 * p) * abs(votes[i])
        for x, v in row.items():
            assert v == mass * prod(
                p if a != b else 1 - p for a, b, p in zip(x, y, err)
            )
        direct = sum(v * F(1, 2 ** distance(x, y)) for x, v in row.items())
        assert direct == mass * prod(1 - p / 2 for p in err)
        moment += direct
    assert all(2 * signed[i] == counts[i] for i in BITS)
    # Retain the maximum over centers before the sum bound of (2).
    ceiling = sum(max(F(1, 2 ** distance(x, y)) for y in CENTERS) for x in WORDS) / 4
    assert 0 < abort < 1 and moment <= ceiling == F(3, 4)
    print(f"adaptive leaves={len(law)}, mean reads={sum(counts)}, "
          f"abort={abort}, moment={moment}")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    full = histories(False)
    hard = harden(full)
    for name, law, target in (("full", full, F(21, 64)), ("hard", hard, F(3, 8))):
        assert best_code(law) == target
        verify_pointwise(law, target)
        print(f"{name} optimum error={target} on all eight input/index pairs")
    adaptive_check()


if __name__ == "__main__":
    main()
