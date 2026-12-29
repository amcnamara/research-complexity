"""Small checks of the actual affine path semantics and equal-count changes."""
from itertools import product, combinations


def subsets(s):
    for n in range(len(s)+1):
        yield from combinations(s, n)


def marker():
    good = []
    for sub in subsets([(0, 0), (1, 0), (1, 1)]):
        if (len(sub) % 2 == 1 and
            sum(x for x, y in sub) % 2 == 0 and
            sum(y for x, y in sub) % 2 == 1):
            good.append(sub)
    assert good == [((0, 0), (1, 0), (1, 1))]
    assert (0, 1) not in good[0]


def transition(mode, b, state):
    s, y, a = state
    if mode == 'factor':
        return s, y ^ (s*b), a
    if mode == 'mask':
        return s ^ b, y, a
    if mode == 'bank0':
        return s, y, a ^ ((1 ^ s)*b)
    if mode == 'bank1':
        return s, y, a ^ (s*b)
    raise ValueError(mode)


def checks():
    tests = 0
    states = list(product(range(2), repeat=3))
    tags = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for mode in ('factor', 'mask', 'bank0', 'bank1'):
        for offered in (False, True):
            lists = []
            for b in range(2):
                rows = [(v, transition(mode, b, v)) for v in states]
                masks = {((v, i), (u, j)) for v, u in rows
                         for i, j in tags[:3+offered]}
                assert len(masks) == 8*(3+offered)
                lists.append(masks)
                # Projecting any odd cover to state coordinates drops even
                # repetitions of the same row, so the eight rows suffice.
                for sub in subsets(rows):
                    if len(sub) % 2 == 0:
                        continue
                    def parity(k):
                        return tuple(sum(row[k][i] for row in sub) % 2
                                     for i in range(3))
                    assert transition(mode, b, parity(0)) == parity(1)
                    tests += 1
            assert not (lists[0] <= lists[1] or lists[1] <= lists[0])
    return tests


def group(x, mask, p, q, a):
    state = (1, 0, a)
    for row in x:
        for b in row:
            state = transition('factor', b, state)
        state = (state[1], 0, state[2])
    state = transition('mask', mask, state)
    for mode, data in [('bank0', p), ('bank1', q)]:
        for b in data:
            state = transition(mode, b, state)
    return state[2]


def routes():
    tests = 0
    for d, w in [(2, 2), (2, 3), (3, 2), (4, 2)]:
        for raw in product(range(2), repeat=d*w):
            x = [raw[i:i+w] for i in range(0, len(raw), w)]
            prod = int(all(sum(row) % 2 == 1 for row in x))
            for p, q in product(product(range(2), repeat=2), repeat=2):
                if (sum(p)+sum(q)) % 2 != 1:
                    continue
                for mask, a in product(range(2), repeat=2):
                    result = group(x, mask, p, q, a)
                    assert result == (a ^ (sum((p, q)[mask ^ prod]) % 2))
                    assert group(x, mask ^ 1, p, q, a) != result
                    tests += 1
    return tests


def packets():
    trials = 0
    # Two spare transitions allow each individual optional tuple to be used.
    for n in range(1, 9):
        for offered in subsets(range(1, n+1)):
            for k in offered:
                edges = [int(i in (k, k+1)) for i in range(n+3)]
                assert all((edges[i], edges[i+1]) != (1, 1) or i in offered
                           for i in range(n+2))
                assert edges[0] == edges[-1] == 0
                assert edges[k] == edges[k+1] == 1
                trials += 1
    return trials


if __name__ == '__main__':
    marker()
    print('marker exact, odd projections', checks())
    print('route changes', routes(), 'tag witnesses', packets())
