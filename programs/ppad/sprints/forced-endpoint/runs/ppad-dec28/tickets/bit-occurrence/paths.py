"""Verify the prescribed carry and return sequence in two.md, on the blue slice."""


def state(n, value, kind, j):
    return (tuple((value >> i) & 1 for i in range(n)),
            tuple(int(kind == 'C' and i == j) for i in range(n)),
            tuple(int(kind == 'R' and i == j) for i in range(n)))


def forward(word):
    x, c, r = word
    indices = range(len(x))
    return (tuple(x[j] ^ c[j] for j in indices),
            (r[0],) + tuple(c[j] & x[j] for j in indices[:-1]),
            tuple((c[j] & (1 - x[j])) | nxt for j, nxt in zip(indices, r[1:] + (0,))))


def backward(word):
    x, c, r = word
    indices = range(len(x))
    t = tuple(nxt | (r[j] & x[j]) for j, nxt in zip(indices, c[1:] + (0,)))
    s = [c[0]] + [r[j] & (1 - x[j]) for j in indices[:-1]]
    s[-1] |= r[-1] & (1 - x[-1])
    return tuple(x[j] ^ t[j] for j in indices), t, tuple(s)


def expected(n):
    for j in reversed(range(n)):
        yield state(n, 0, 'R', j)
    for value in range(1 << n):
        # The number of low ones determines the explicit block of states.
        stop = (value ^ (value + 1)).bit_length() - 1
        for j in range(min(stop + 1, n)):
            yield state(n, value + 1 - (1 << j), 'C', j)
        if stop < n:
            for j in reversed(range(stop + 1)):
                yield state(n, value + 1, 'R', j)


def check(n):
    path = list(expected(n))
    assert len(path) == len(set(path)) == 4 * ((1 << n) - 1)
    assert backward(path[0]) == path[0] != forward(path[0])
    for u, v in zip(path, path[1:]):
        assert forward(u) == v and backward(v) == u
    assert backward(forward(path[-1])) != path[-1]
    return len(path) - 1


if __name__ == '__main__':
    print([check(n) for n in range(1, 11)])
