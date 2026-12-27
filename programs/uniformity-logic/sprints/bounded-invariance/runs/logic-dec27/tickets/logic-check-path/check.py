"""Independent finite checks for the bounded path statement. Run with python3."""

from itertools import permutations, product


def edges(order):
    return set(zip(order, order[1:]))


def compile_test(r, predicate):
    """Use labels 1 through size and a set of directed edges."""
    def evaluate(size, arcs):
        m = 1
        while 2 * (1 + m + m**r) < size:
            m += 1
        if 2 * (1 + m + m**r) != size or len(arcs) != size - 1:
            return False
        vertices = set(range(1, size + 1))
        starts = vertices.difference(v for _, v in arcs)
        if len(starts) != 1:
            return False
        successor = dict(arcs)
        path = [starts.pop()]
        for _ in range(size - 1):
            if path[-1] not in successor:
                return False
            path.append(successor[path[-1]])
        if set(path) != vertices or edges(path) != arcs:
            return False
        word = ''.join('1' if a < b else '0' for a, b in zip(path[::2], path[1::2]))
        return word[0] == '1' and predicate(word[1:1+m], word[1+m:])

    return evaluate


def singletons():
    orders = list(permutations(range(1, 7)))
    for target in product('01', repeat=2):
        test = compile_test(2, lambda x, y: (x, y) == target)
        wins = [p for p in orders if test(6, edges(p))]
        tails = [p[2:] for p in wins if p[:2] == (1, 2)]
        assert len(wins) == 90 and len(tails) == 6
        for tail in tails:
            assert not test(6, edges((2, 1) + tail))
        print(target, len(wins), 'acceptances,', len(tails), 'swap tails')


def nonpaths():
    test = compile_test(2, lambda x, y: True)
    for p in permutations(range(1, 7)):
        # The path component and the cycle together have five edges and one source.
        cycle = edges(p[:3]) | edges(p[3:] + (p[3],))
        assert not test(6, cycle)
        for arc in product(p, repeat=2):
            assert not test(6, edges(p) ^ {arc})
    print('720 disconnected examples and 25920 single-edge changes rejected')


def cutoffs():
    # For r=2 the first two supported sizes are 6 and 14.
    any_pair = compile_test(2, lambda x, y: True)
    first_at_two = compile_test(2, lambda x, y: (x, y) == ('11', '1111'))
    for size in range(15):
        increasing = tuple(range(1, size + 1))
        assert any_pair(size, edges(increasing)) == (size in (6, 14))
        assert first_at_two(size, edges(increasing)) == (size == 14)
        if size <= 6:
            for order in permutations(increasing):
                assert not first_at_two(size, edges(order))
    assert not first_at_two(14, edges((2, 1) + tuple(range(3, 15))))
    # Same size, different fixed exponent and hence a different split.
    linear = compile_test(1, lambda x, y: (x, y) == ('111', '111'))
    assert linear(14, edges(range(1, 15)))
    print('cutoff, unsupported sizes and exponent-dependent split passed')


if __name__ == '__main__':
    singletons()
    nonpaths()
    cutoffs()
