"""Fixed structural tests from bounds.md. No instance input."""
from collections import Counter
from itertools import product


def layers(t, h):
    """Check the one-exception distance jump on every prescribed edge."""
    assert min(t, h) >= 2
    widths = [1] * t + [2] * h
    blocks = []
    M = 1
    for width in widths:
        blocks.append(range(M, M + width))
        M += width
    # Rows are constants '0', '1' or the integer address of a copy.
    F, G = ['0'], ['0']
    for i, block in enumerate(blocks):
        for j in range(len(block)):
            F.append(blocks[i-1][j % widths[i-1]] if i else '1')
            G.append(blocks[i+1][j] if i+1 < t+h else '0')
    uses = Counter(a for a in F + G if isinstance(a, int))
    assert len(F) == len(G) == M and F[0] == G[0] == '0'
    assert uses.total() == 2 * M - 5
    assert max(uses.values()) == 3 and {i for i in uses if uses[i] == 3} == {t}

    def apply(rows, v):
        return [v[a] if isinstance(a, int) else int(a) for a in rows]

    words = [[0] + [int(i < k) for i, block in enumerate(blocks) for _ in block]
             for k in range(t + h + 1)]
    assert apply(G, words[0]) == words[0] == [0] * M
    assert apply(F, words[-1]) == words[-1] != apply(G, words[-1])
    distances = []
    for v, w in zip(words, words[1:]):
        assert apply(F, v) == w and apply(G, w) == v
        distances.append(sum(a != b for a, b in zip(v, w)))
    assert distances == widths
    assert distances[t-2] + distances[t] > 2 * distances[t-1]


def delays(m):
    """Test the predicted lag, including both orderings and equal delays."""
    runs = 0
    for table in product((0, 1), repeat=4):
        if sum(table) % 2 == 0:
            continue
        for p, q in product(range(1, m+1), repeat=2):
            if table in ((1, 0, 0, 0), (1, 1, 1, 0)):  # NOR or NAND
                start, period = 2 * m, p + q
            else:
                start = m * m + 2 * m
                # An AND has one satisfying pair. An OR has one failing pair.
                exceptional = table.index(1 if sum(table) == 1 else 0)
                positive = 1 if sum(table) == 1 else 0
                period = p if exceptional // 2 == positive else q
                assert positive in (exceptional // 2, exceptional % 2)
            for seed in product((0, 1), repeat=m):
                y = list(seed)
                for t in range(m, start + period + 4*m):
                    y.append(table[2*y[t-p] + y[t-q]])
                assert y[start:-period] == y[start+period:], (table, m, p, q, seed)
                runs += 1
    return runs


if __name__ == '__main__':
    sizes = (2, 3, 7, 25, 100)
    for t, h in product(sizes, repeat=2):
        layers(t, h)
    print('one-exception paths', len(sizes)**2)
    print('two-delay sequences', sum(delays(m) for m in range(1, 7)))
