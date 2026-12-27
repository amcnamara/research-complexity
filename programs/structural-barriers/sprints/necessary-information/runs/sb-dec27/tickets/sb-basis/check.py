"""Exact small controls for a paired noisy report. Python standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

N, G = 9, 5
WORDS = range(1 << N)


def one_pair():
    """Uniform (A,B), only B read, condition on seeing ones, predict (0,0)."""
    for count in (1, 2, 5, 12):
        masses = Counter()
        for a, b in product((0, 1), repeat=2):
            masses[a, a ^ b] += (3 if b else 1) ** count
        total = sum(masses.values())

        def mean(f):
            return sum(v * F(f(*e)) for e, v in masses.items()) / total

        h = mean(lambda x, y: x == y)
        assert h == F(1, 1 + 3**count)
        assert mean(lambda x, y: x) == mean(lambda x, y: y) == F(1, 2)
        assert mean(lambda x, y: (x + y - 1) ** 2) == h
        moment = mean(lambda x, y: F(1, 2 ** (x + y)))
        separate = mean(lambda x, y: F(1, 2**x)) * mean(lambda x, y: F(1, 2**y))
        assert moment == F(1, 2) + h / 8 < separate == F(9, 16)
        print(f"one pair, votes={count}, match={h}, joint={moment}, product={separate}")


def lists():
    """Check every B estimate and every assignment on every eligible first mask."""
    full = (1 << N) - 1
    b_list = [(1 << j) - 1 for j in range(N + 1)]
    a_list = [
        word for word in WORDS
        if len({((word >> j) & 7).bit_count() % 2 for j in (0, 3, 6)}) == 1
    ]
    assert (len(b_list), len(a_list)) == (10, 128)
    assert sum((len(code) - 1).bit_length() for code in (a_list, b_list)) == 11
    lookup = {}
    for mask in WORDS:
        if mask.bit_count() == G:
            # A fixed tie rule uses the last list index with this projection.
            lookup[mask] = {word & mask: j for j, word in enumerate(a_list)}
            assert set(lookup[mask]) == {w & mask for w in WORDS}
    assert len(lookup) == comb(N, G)
    matches = [0] * N
    for estimate in WORDS:
        i = next(j for j, b in enumerate(b_list) if (b ^ estimate).bit_count() == N - G)
        mask = full ^ (b_list[i] ^ estimate)
        assert mask in lookup
        for j in range(N):
            matches[j] += (mask >> j) & 1
        for a, k in lookup[mask].items():
            assert a_list[k] & mask == a
    assert sum(matches) == G * len(WORDS)
    print(f"masks={len(lookup)}, projections={sum(map(len, lookup.values()))}, "
          f"match counts={matches}")
    return matches


def measurement_law(trials):
    """Each trial is two physical reads. Mark the first and tenth completed bits."""
    # Completed measurements, wrong first B, wrong first measured A.
    law = Counter({(0, False, False): 1})
    steps = Counter()
    for x, y in product((0, 1), repeat=2):
        # 0 denotes a correct reply. Disagreement returns the gap to zero.
        steps[x == y, x == y == 1] += 3 ** (2 - x - y)
    assert sum(steps.values()) == 16
    for _ in range(trials):
        new = Counter()
        for (k, b, a), mass in law.items():
            if k == N + G:
                new[k, b, a] += mass * 16
                continue
            for (done, wrong), weight in steps.items():
                state = (k + int(done), b or (k == 0 and wrong), a or (k == N and wrong))
                new[state] += mass * weight
        law = new
    denom = 16**trials
    assert sum(law.values()) == denom
    success = sum(v for (k, _, _), v in law.items() if k == N + G)
    for b, a in product((False, True), repeat=2):
        assert F(law[N + G, b, a], success) == F(9 ** (2 - b - a), 100)
    abort = 1 - F(success, denom)
    assert abort == sum(
        F(comb(trials, j) * 5**j * 3**(trials - j), 8**trials) for j in range(N + G)
    )
    return abort


def replay(matches, trials):
    abort = measurement_law(trials)
    errors = []
    for hit in (F(1, 10), F(9, 50)):  # A and parity on a matched position
        risk = [abort / 2 + (1 - abort) * (F(k, len(WORDS)) * hit +
                (1 - F(k, len(WORDS))) / 2) for k in matches]
        mean = sum(risk) / N
        assert mean == abort / 2 + (1 - abort) * (G * hit + F(N - G, 2)) / N
        shifts = Counter(seed % N for seed in range(1 << 16))
        dyadic = [sum(shifts[j] * risk[(i + j) % N] for j in range(N)) / (1 << 16)
                  for i in range(N)]
        errors.append((mean, min(dyadic), max(dyadic)))
    print(f"read cap={2 * trials}, abort={abort}")
    for name, (ideal, low, high) in zip(("first", "parity"), errors):
        print(f"  {name} uniform={ideal} ({float(ideal):.9f}), "
              f"16-bit shift range=[{float(low):.9f},{float(high):.9f}]")
    return errors


def main():
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    one_pair()
    matches = lists()
    assert replay(matches, 27)[1][1] > F(1, 3)
    assert max(high for _, _, high in replay(matches, 28)) < F(1, 3)


if __name__ == "__main__":
    main()
