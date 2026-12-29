"""Permutation and rectangle checks on three groups with one bit per pair."""
from itertools import product, combinations
from collections import defaultdict

GROUPS = (0, 1, 2)
LOCAL = tuple(product((0, 1), repeat=3))
STATES = tuple(product((0, 1), repeat=2))
PAIRS = tuple(combinations(GROUPS, 2))


def data(choice):
    toggle, bit = {}, {}
    for i, q in enumerate(choice):
        toggle[i] = q[0]
        for p, j in enumerate(a for a in GROUPS if a != i):
            bit[i, j] = q[p+1]
    return toggle, bit


def layer(state, name, b):
    z, t = state
    if name == "toggle":
        return z ^ b, t
    if name == "store":
        return z, t ^ b
    assert name == "add"
    return z ^ (t & b), t


def run(choice):
    a, x = data(choice)
    answer = (sum(a.values()) + sum(x[i, j]*x[j, i] for i, j in PAIRS)) % 2
    tape = [(i, "toggle", a[i]) for i in GROUPS]
    for i, j in PAIRS:
        tape.extend([(i, "store", x[i, j]), (j, "add", x[j, i]),
                     (i, "store", x[i, j])])
    state = (0, 0)
    counts = [0, 0, 0]
    for i, operation, b in tape:
        options = {s: layer(s, operation, b) for s in STATES}
        assert set(options.values()) == set(STATES)
        counts[i] += len(options)
        state = options[state]
    assert state == (answer, 0)
    return tuple(counts), answer


def rectangles(answers, single):
    rows = defaultdict(set)
    signs = defaultdict(set)
    for q, value in answers.items():
        rem = q[:single] + q[single+1:]
        if not value:
            rows[q[single]].add(rem)
        signs[rem].add(value)
    assert all(s == {0, 1} for s in signs.values())
    best = 0
    for length in range(1, 1+len(LOCAL)):
        for subset in combinations(LOCAL, length):
            common = set.intersection(*(rows[a] for a in subset))
            best = max(best, length*len(common))
    # D=2 cross coordinates. Check with all internal bits left free.
    assert best * 4 <= len(answers)
    return best


def checks():
    words = {}
    counts = set()
    for q in product(LOCAL, repeat=3):
        profile, words[q] = run(q)
        counts.add(profile)
    assert counts == {(20, 16, 12)} and sum(words.values()) == 256
    print("words, positives, profile, largest negative rectangles",
          len(words), sum(words.values()), counts.pop(),
          [rectangles(words, i) for i in GROUPS])


if __name__ == "__main__":
    checks()
