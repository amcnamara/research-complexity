"""Finite controls on fixed two-edge labels and unordered block collisions."""

from itertools import product


def lookup(data, requests, block):
    m = len(data)
    rows = [(i//block, 0, -1, data[i:i+block]) for i in range(0, m, block)]
    rows.extend((a//block, 1, i, a % block) for i, a in enumerate(requests))
    current = None
    answers = []
    for _, kind, serial, value in sorted(rows):
        if not kind:
            current = value
        else:
            answers.append((serial, current[value]))
    return tuple(x for _, x in sorted(answers))


def collisions():
    checks = 0
    for m in range(2, 7):
        for data in product((0, 1), repeat=m):
            for req in product(range(m), repeat=4):
                assert lookup(data, req, 4) == tuple(data[a] for a in req)
                checks += 1
    print("colliding and reordered requests", checks)


def dummy():
    checks = 0
    for m in range(1, 6):
        for sink in product((0, 1), repeat=m):
            for h in range(1, m+1):
                window = sink[:h] + (0,)*(m-h)
                zero = (0,)*(m+2)
                mid = (0,)*m + (1, 0)
                end = window + (1, 1)

                def forward(v):
                    return tuple(v[-2]*b for b in window) + (1, v[-2])

                def backward(v):
                    return (0,)*m + (v[-1], 0)

                assert backward(zero) == zero
                assert {(x, forward(x)) for x in product((0, 1), repeat=m+2)
                        if backward(forward(x)) == x} == {(zero, mid), (mid, end)}
                assert end[0] == sink[0]
                assert sum(a != b for a, b in zip(end, sink)) <= m-h
                checks += 1
    print("truncated labels on both colours", checks)


if __name__ == "__main__":
    collisions()
    dummy()
