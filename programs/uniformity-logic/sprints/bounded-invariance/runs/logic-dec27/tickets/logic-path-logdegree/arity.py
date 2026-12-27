"""Finite one-relation checks, using supplied histories from the radix ticket."""
from itertools import permutations, product
from compiler import stationary, moving
from fixtures import history


def key(order, tile, s, x, y, pad):
    endpoints = order[0], order[-1]
    tag = tuple(endpoints[tile >> i & 1] for i in range(s))
    return endpoints+tag+x+y+(order[0],)*pad


def encode(tiles, m, b, pad, choice):
    order = tuple(range(m))
    address = list(product(order, repeat=b))
    s = (len(tiles.tiles)-1).bit_length()
    d = 2*b+s+2+pad
    rows = history(tiles, len(address), len(address), choice)
    relation = {(0,)*d}
    for y, row in zip(address, rows, strict=True):
        for x, tile in zip(address, row, strict=True):
            relation.add(key(order, tile, s, x, y, pad))
    assert len(relation) == m**(2*b)+1 and all(len(e) == d for e in relation)
    return d, relation


def holds(tiles, order, d, relation):
    if len(order) < 2 or {i for i in order if (i,)*d in relation} != {order[0]}:
        return False
    s = (len(tiles.tiles)-1).bit_length()
    b, pad = divmod(d-s-2, 2)
    address = list(product(order, repeat=b))
    previous = []
    for j, y in enumerate(address):
        row = []
        for i, x in enumerate(address):
            tags = [u for u in range(len(tiles.tiles))
                    if key(order, u, s, x, y, pad) in relation]
            if len(tags) != 1:
                return False
            u, = tags
            tile = tiles.tiles[u]
            if (i == 0) != (tile[0] is None) or (i+1 == len(address)) != (tile[2] is None):
                return False
            if not j and not tiles.initial_ok(tile):
                return False
            if j+1 == len(address) and not tiles.final_ok(tile):
                return False
            if i and u not in tiles.h[row[-1]]:
                return False
            if j and u not in tiles.v[previous[i]]:
                return False
            row.append(u)
        previous = row
    return True


def cases():
    checks = orders = 0
    for m, b, pad in product([2, 3, 4], [1, 2], [0, 1]):
        for tiles, choice, expected in [
                (stationary(), {}, True), (moving(), {}, m**b >= 3),
                (moving(), {0: 1}, False)]:
            d, relation = encode(tiles, m, b, pad, choice)
            given = tuple(range(m))
            results = {o: holds(tiles, o, d, relation) for o in permutations(given)}
            assert results[given] == expected
            assert not any(v for o, v in results.items() if o[0] != 0)
            assert (len(set(results.values())) == 2) == expected
            orders += len(results)
            checks += 1
            if expected:
                # Zero, two and misplaced diagonal entries must all fail
                # on the original order. So must a missing tile or two tags.
                altered = relation-{(0,)*d}
                assert not holds(tiles, given, d, altered)
                assert not holds(tiles, given, d, altered | {(1,)*d})
                assert not holds(tiles, given, d, relation | {(1,)*d})
                one = min(altered)
                assert not holds(tiles, given, d, relation-{one})
                s = (len(tiles.tiles)-1).bit_length()
                other = next(k for t in range(2)
                             if (k := key(given, t, s, (0,)*b, (0,)*b, pad)) not in relation)
                assert not holds(tiles, given, d, relation | {other})
                checks += 5
    for m in (0, 1):
        assert not holds(stationary(), tuple(range(m)), 8, set())
    print("order evaluations, cases including guard changes", orders, checks+2)


if __name__ == "__main__":
    cases()
