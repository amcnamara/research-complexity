"""Exact controls for the decoded endpoint bounds. No external packages."""

from collections import Counter
from itertools import product
from math import prod


def residual(row, word):
    # Two target bits above two three-bit linear forms.
    lo = (row & word).bit_count() & 1
    hi = ((row >> 3) & word).bit_count() & 1
    return (row >> 6) ^ (lo | (hi << 1))


def read(rows, tag):
    return residual(rows[0], tag[1]), residual(rows[1], tag[0])


def valid(rows, tag):
    return all((w != 0) == (r == 0) for w, r in zip(tag, read(rows, tag)))


def component():
    # The two endpoints are independent tests. The middle choice is a
    # function of its own observation, even on unused decoder branches.
    tags = ((0, 1), (0, 0), (0, 2))
    d = (0, 3)
    counts = Counter()
    for rows in product(range(256), repeat=2):
        u, w, y = (read(rows, z) for z in tags)
        assert read(rows, d) == tuple(a ^ b ^ c for a, b, c in zip(u, w, y))
        pred = [None, 0 if w == (0, 0) else None,
                1 if y[0] & 1 and y[1] == 0 else None]
        succ = [1 if u[0] & 1 and u[1] == 0 else None,
                2 if w == (0, 0) else None, None]
        edges = {(i, j) for i, j in enumerate(succ) if j is not None and pred[j] == i}
        flow = [0, 0, 0]
        for a, b in edges:
            flow[a] -= 1
            flow[b] += 1
        answers = (tags[0], d, tags[2])
        assert sum(flow) == 0
        for i, sign in enumerate(flow):
            if sign:
                assert valid(rows, answers[i])
                counts["sink" if sign == 1 else "source"] += 1
        if flow[1]:
            assert not valid(rows, tags[1]) and d not in tags
            counts["middle sink" if flow[1] > 0 else "middle source"] += 1
        if len(edges) == 2 and not valid(rows, d):
            assert flow[1] == 0
            counts["invalid balanced middle with both edges"] += 1
        counts["inputs"] += 1
    assert counts == {
        "inputs": 65536, "middle sink": 1024, "middle source": 1024,
        "source": 3072, "sink": 3072,
        "invalid balanced middle with both edges": 512,
    }
    print(dict(counts))


def contrast(tag, residual_value):
    return ((-3, 1, 1, 1) if tag == 0 else (1, -1, 0, 0))[residual_value]


def weighted_terms():
    # Six sites. Fix R(w) = 0 at the zero tag. The other tag d has
    # word 1 everywhere. Under the uniform input, R(d) is then uniform.
    # Conditional on both residuals the proof reduces D to these two tags.
    # This checks the reduced expression, without enumerating raw matrices.
    values = (0, 1, 2, 3)
    for tag in (0, 1):
        assert sum(contrast(tag, v) for v in values) == 0
    fiber = Counter((residual(row, 0), residual(row, 1)) for row in range(256))
    assert len(fiber) == 16 and set(fiber.values()) == {16}
    a = c = contrast(0, 0)**3
    incoming = outgoing = 0
    for r in product(values, repeat=6):
        b = prod(contrast(1, v) for v in r[:3])
        e = prod(contrast(1, v) for v in r[3:])
        weight = 2 - a - b - c - e + a*e + b*c
        # On this observation the reporting vertex proposes both edges.
        # Incoming reciprocal test is invalidity at d, outgoing always accepts.
        # These are local signed terms, with no conditions on other vertices.
        present = any(r)
        if not present:
            assert weight == 0
        incoming += weight * present
        outgoing -= weight
    assert incoming == -outgoing == 56 * 4**6
    print("4096 conditional residuals, signed totals", incoming, outgoing)


if __name__ == "__main__":
    component()
    weighted_terms()
