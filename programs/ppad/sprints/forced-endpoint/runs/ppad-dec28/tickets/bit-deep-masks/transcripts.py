"""Finite check of the auxiliary bank using transcript prefixes.
No physical circuit or generated graph is used.
"""

from random import Random

from core import BASIC, STAR, Core, mixed, polarity, truth
from panels import prepare
from windows import row

CALLS = 20


class Stage(Exception):
    """At the supplied end of the transcript."""


class Wrong(Exception):
    """Mismatch detected by simultaneous verification."""


def check(p, y, data):
    """Return one extension, or a transcript swap. None indicates rejection."""
    pos = 0
    answer = None
    results = []

    def ask(q):
        nonlocal pos, answer
        end = pos + p.n
        digits = data[pos:end]
        if not p.check_part(q, digits):
            raise Wrong
        if len(digits) < p.n:
            answer = p.next_digit(q, digits)
            raise Stage
        role = int(p.word(digits))
        if end == len(data):
            answer = role
            raise Stage
        if data[end] != role:
            raise Wrong
        pos = end+1
        return role

    core = Core(p, ask)
    block = CALLS * (p.n + 1)
    x = y
    try:
        for j in (1, 2):
            result = core.partner(x)
            if result is None:
                raise Wrong
            results.append(result)
            assert pos <= j*block
            while pos < j*block:
                ask((0,) * p.n)
            x = result
    except Stage:
        return y, data+(answer,)
    except Wrong:
        return None
    if pos != len(data) or x != y:
        return None
    return results[0], data[block:] + data[:block]


def test_path(p, y, rng):
    # Start arguments are drawn from the core domain.
    path = ()
    total = 2 * CALLS * (p.n + 1)
    for i in range(total):
        same, path = check(p, y, path)
        assert same == y and len(path) == i+1
        if i % 7 == 0:
            j = rng.randrange(i+1)
            radix = 2 if j % (p.n+1) == p.n else 5
            bad = path[:j] + ((path[j] + 1) % radix,) + path[j+1:]
            assert check(p, y, bad) is None
    other, rev = check(p, y, path)
    assert polarity(other) == -polarity(y)
    assert check(p, other, rev) == (y, path)
    for j in range(p.n, total, p.n+1):
        bad = rev[:j] + (1-rev[j],) + rev[j+1:]
        assert check(p, other, bad) is None
    return total


def cases(inst, seed):
    p = prepare(inst)
    rng = Random(seed)
    names = []
    while len(names) < 12:
        u = []
        for edge in inst:
            u.append(rng.choice(sorted(row(edge, u))))
        if tuple(u) == p.w:
            continue
        names.append((tuple(u), 0, {}, 0))
        i = rng.randrange(1, len(u)+1)
        v = tuple(u[:i])
        for t in (i, len(u)):
            labels = truth(inst, p, v, t)
            names.extend([(v, t, labels, side) for side in (-1, 1)])
            if labels:
                k = min(labels)
                names.append((v, t, {**labels, k: (labels[k]+1) % 3}, 1))
    return len(names), sum(test_path(p, y, rng) for y in names), p.calls


if __name__ == "__main__":
    for graph in (BASIC, STAR, mixed(9, 42)):
        print("starts, extensions, role calls inside visible checks", cases(graph, 22))
