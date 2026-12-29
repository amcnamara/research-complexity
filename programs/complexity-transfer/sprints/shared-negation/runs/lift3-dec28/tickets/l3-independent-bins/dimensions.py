"""Small deterministic checks of data support, rank, and cancellations."""
from itertools import product


def propagate(rows, neighbors, data):
    current = [set(row) for row in rows]
    for _ in range(1 + sum(map(len, current))):
        nxt = [{t for t in row if all(
            any(data(i, p, t[p]) == data(j, q, u[q]) for u in current[j])
            for p, (j, q) in enumerate(neighbors[i]))}
            for i, row in enumerate(current)]
        if current == nxt:
            return current
        current = nxt
    raise AssertionError("positive deletion did not terminate")


def dimension(row, q):
    def encode(t):
        return sum(1 << (q*i+x) for i, x in enumerate(t))

    zero = encode(min(row))
    basis = {}
    for t in row:
        v = encode(t) ^ zero
        while v and v.bit_length() in basis:
            v ^= basis[v.bit_length()]
        if v:
            basis[v.bit_length()] = v
    return len(basis)


def layout(length, left, right, f, g, coin):
    # Two reserved sockets, a reader path, and a return edge for parity.
    # On H the low bit is parity and high bit payload. On a connection
    # a set bit 2 indicates a symbol, and zero is the empty response.
    neighbors = [[(1, 2)]]
    end = length + 1
    for i in range(1, end+1):
        neighbors.append([(end if i == 1 else i-1, 1),
                          (1 if i == end else i+1, 0)]
                         + ([(0, 0)] if i == 1 else [(end+1, 0)] if i == end else []))
    neighbors.append([(end, 2)])
    masks = [{(0,), (4+left,)}]
    for i in range(1, end+1):
        row = set()
        for p, v in product(range(2), repeat=2):
            if i == 1:
                for s in range(4):
                    bit = (s & f).bit_count() % 2
                    row.add((p, 2*bit+(p ^ coin), 4+s))
            elif i == end:
                for c in range(8):
                    if v == c // 4:
                        row.add((2*v+p, p ^ ((g & c).bit_count() % 2), c))
            else:
                row.add((2*v+p, 2*v+p))
        masks.append(row)
    masks.append({(0,), (4+right,)})

    def data(i, p, x):
        return x if i in (0, end+1) or p == 2 else x // 2

    kept = propagate(masks, neighbors, data)
    assert all(len(row) == 1 + (0 < i <= end) for i, row in enumerate(kept))
    assert sum(dimension(row, 8) for row in kept) == end
    demand = 0
    for i, row in enumerate(kept[1:-1], 1):
        assert len({tuple(data(i, p, x) for p, x in enumerate(t)) for t in row}) == 1
        d, = {(t[0] ^ t[1]) % 2 for t in row}
        demand ^= d
    assert demand == coin ^ (((left & f).bit_count() % 2) *
                             ((right & g).bit_count() % 2))


def cancellation():
    neighbors = [[(1, 0)], [(0, 0), (2, 0)], [(1, 1)]]
    masks = [{(0,)}, {(0, 0), (1, 0), (1, 1)}, {(1,)}]
    assert dimension(masks[1], 2) == 2
    assert [sum(t[i] for t in masks[1]) % 2 for i in range(2)] == [0, 1]
    assert not any(propagate(masks, neighbors, lambda i, p, x: x))
    assert dimension(masks[1] | {(0, 1)}, 2) == 2


def bins():
    trials = 0
    for dims in product(range(5), repeat=3):
        for w in range(1, 7):
            for z in range(11):
                lo = (w*sum(dims)+z)//w*w
                for d in dims:
                    choices = [e for e in range(d+1)
                               if w*(sum(dims)-d+e)+z >= lo]
                    assert choices == [d]
                    trials += 1
    return trials


if __name__ == "__main__":
    layouts = 0
    for args in product(range(2, 9), range(4), range(4), range(1, 4),
                        range(1, 4), range(2)):
        layout(*args)
        layouts += 1
    cancellation()
    print(f"{layouts} payload layouts, cancellation and {bins()} local dimension tests")
