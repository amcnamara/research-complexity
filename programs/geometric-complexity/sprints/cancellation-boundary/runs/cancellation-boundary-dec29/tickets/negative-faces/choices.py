"""Small signed maximum graphs, with rational perturbations and shared nodes."""

from itertools import product
from random import Random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def values(graph, z, scale):
    # All inputs and constants scaled by the same positive denominator.
    v = []
    winners = []
    for slots in graph:
        scores = [scale * b + dot(p, z) + dot(c, v) for b, p, c in slots]
        v.append(max(scores))
        winners.append([i for i, val in enumerate(scores) if val == v[-1]])
    return v, winners


def split(graph, winners):
    result = []
    for i, slots in enumerate(graph):
        tied = [(slots[k][1], slots[k][2]) for k in winners[i]]
        lo = [max([0] + [-c[j] for _, c in tied]) for j in range(i)]
        hi = [max([0] + [c[j] for _, c in tied]) for j in range(i)]
        below = tuple(lo + hi)
        above = []
        for p, c in tied:
            coeff = [lo[j] + c[j] for j in range(i)] + [hi[j] - c[j] for j in range(i)]
            assert min(coeff, default=0) >= 0
            above.append((p, tuple(coeff)))
        result.append((above, below))
    return result


def ancestors(split_graph):
    # Trace the actual dependencies of the negative output.
    top, bot = set(), {len(split_graph) - 1}
    for i in reversed(range(len(split_graph))):
        above, below = split_graph[i]
        deps = ([c for _, c in above] if i in top else []) + (
            [below] if i in bot else []
        )
        top.update(j for j in range(i) if any(c[j] for c in deps))
        bot.update(j for j in range(i) if any(c[i + j] for c in deps))
    return sorted(top)


def route(split_graph, selected, neg):
    n = len(split_graph)
    top, bot = [0] * n, [0] * n
    (bot if neg else top)[-1] = 1
    coeff = [0, 0, 0]
    for i in reversed(range(n)):
        above, below = split_graph[i]
        p, c = above[selected[i]]
        for j in range(3):
            coeff[j] += p[j] * top[i]
        for j in range(i):
            top[j] += c[j] * top[i] + below[j] * bot[i]
            bot[j] += c[i + j] * top[i] + below[i + j] * bot[i]
    return tuple(coeff)


def check(graph):
    u = (-1, 0, 0)
    base, win = values(graph, u, 1)
    signed = split(graph, win)
    marked = ancestors(signed)
    codes = {}
    samples = {}
    tied = 0
    scale = 10**8
    for z in product(range(-2, 3), repeat=3):
        near, newwin = values(
            graph, [scale * x + y for x, y in zip(u, z, strict=True)], scale
        )
        a, b, chosen = [], [], []
        for i, (above, below) in enumerate(signed):
            data = a + b
            scores = [dot(p, z) + dot(c, data) for p, c in above]
            a.append(max(scores))
            b.append(dot(below, data))
            assert near[i] - scale * base[i] == a[-1] - b[-1]
            options = [k for k, val in enumerate(scores) if val == a[-1]]
            assert newwin[i] == [win[i][k] for k in options]
            chosen.append(options[0])
            tied += len(options) > 1
        key = tuple(chosen[i] for i in marked)
        slope = route(signed, chosen, True)
        assert codes.setdefault(key, slope) == slope
        assert dot(slope, z) == b[-1]
        assert dot(route(signed, chosen, False), z) == a[-1]
        samples[z] = b[-1]
    for z, val in samples.items():
        assert max(dot(c, z) for c in codes.values()) == val
    return len(codes), tied, len(set(codes.values()))


def graphs():
    # Even negative parity on the path through the first gate.
    yield [
        [(0, (0, 1, 0), ()), (0, (0, 0, 1), ())],
        [(0, (0, 0, 0), (-1,)), (0, (0, 0, 0), (0,))],
        [(0, (0, 0, 0), (0, -1))],
    ]
    rng = Random(12039)
    for _ in range(80):
        graph = []
        for i in range(6):
            slots = []
            for _ in range(rng.randrange(1, 4)):
                p = tuple(rng.randrange(-2, 3) for _ in range(3))
                c = tuple(rng.randrange(-2, 3) for _ in range(i))
                # Sometimes force the slots to meet at the base direction.
                bias = p[0] if rng.randrange(4) else rng.randrange(-1, 2)
                slots.append((bias, p, c))
            graph.append(slots)
        yield graph


if __name__ == "__main__":
    cases = [check(graph) for graph in graphs()]
    print("networks, perturbations", len(cases), len(cases) * 125)
    print(
        "codes, tied gates and negative slopes",
        tuple(map(sum, zip(*cases, strict=True))),
    )
    print("even parity", cases[0])
