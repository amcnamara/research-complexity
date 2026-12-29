"""Check both directions of the control-dependent recovery permutations."""
from itertools import combinations
from random import Random

from incidence import cuts, graph

edges = graph(2)
r, g, R, k = len(edges), 3, 64, 5
width = 4*g
lanes = (1 << width)-1
rng = Random(430)
seed_pos = (0, 0, 0)


def rotate(bundles, by):
    assert 0 <= by < R
    ans = bundles
    for d in range(R.bit_length()-1):
        if by >> d & 1:
            ans = [ans[(c+(1 << d)) % R] for c in range(R)]
    assert ans == bundles[by:]+bundles[:by]
    return ans


def replay(words, sparse, labels):
    # One integer is a bundle of independent lanes. No cross-lane
    # arithmetic. Use the same fixed edges and the same exceptional pin.
    requested = set(labels) if sparse else {b for b, _ in labels}
    seed = lanes if words[0][0] & 1 else 0
    state = [[seed]*8 for _ in range(R)]
    active = [set() for _ in range(R)]
    for b in range(R):
        for j, (u, v) in enumerate(edges):
            if (j if sparse else b) not in requested:
                continue
            c = (b+j) % R
            active[c].add(j)
            val = words[b][j]
            if (b, j) == seed_pos[:2]:
                val &= ~1
            state[c][u] ^= val
            state[c][v] ^= val
    answers = [[0]*R for _ in labels]
    for c, js in enumerate(active):
        assert len(js) <= k
        cut = cuts(edges, js)
        for i, req in enumerate(labels):
            j = req if sparse else (c-req[0]) % R
            if j >= r:
                continue
            acc = 0
            for v in range(8):
                if (cut[j] >> v) & 1:
                    acc ^= state[c][v] ^ seed
            if (c, j) == seed_pos[:2]:
                acc |= seed & 1
            answers[i][c] = acc
    for i, req in enumerate(labels):
        if sparse:
            assert rotate(answers[i], req) == [x[req] for x in words]
        else:
            b, row = req
            moved = rotate(answers[i], b)
            for j in range(r):
                assert ((moved[j] ^ words[b][j]) >> (row*4)) & 15 == 0


def sample():
    return [[rng.randrange(lanes+1) for _ in range(r)] for _ in range(R)]


if __name__ == "__main__":
    columns = 0
    for size in range(k+1):
        for mask in combinations(range(r), size):
            replay(sample(), True, mask)
            columns += 1
    examples = [[], [(0, 0)], [(0, 0), (0, 1), (0, 2), (63, 2), (63, 1)],
                [(q, 2) for q in (61, 62, 63, 0, 1)]]
    population = [(j, h) for j in range(R) for h in range(g)]
    for _ in range(500):
        examples.append(sorted(rng.sample(population, rng.randrange(k+1))))
    for example in examples:
        replay(sample(), False, example)
    print("Recovered digit sets", columns, "and row sets", len(examples))
