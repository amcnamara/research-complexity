"""Independent canonical relabeling test, including endpoint and offset cases."""
from itertools import product
from random import Random


def swap(y, a):
    if y == 1:
        return a
    return 1 if y == a else y


def experiment(L, left, right, seed):
    # Optional exterior blank runs. One odd internal blank run.
    rng = Random(seed)
    tags = [0]*left + [1]*8 + [0]*9 + [1]*8 + [0]*right
    lengths = [L]*(len(tags)-1)+[2*L-1]
    N = sum(lengths)
    ids = [j for j, size in enumerate(lengths) for _ in range(size)]
    split = (left+8+4)*L
    changes = [j for j in range(1, N) if tags[ids[j]] != tags[ids[j-1]]]
    bands = [range(t-2*L, t+2*L+1) for t in changes]
    assert not any(split in band for band in bands)
    truth = []
    for cuts in product(*bands):
        tag = tags[0]
        mark = []
        for j in range(N):
            if j in cuts:
                tag ^= 1
            mark.append(tag)
        assert mark[split-1] == mark[split] == 0
        assert all(mark[i] for i in range(N) if ids[i] in (left+3, left+20))
        truth.append(mark)

    v = []
    for j, size in enumerate(lengths):
        y = [rng.randint(1, 3) if tags[j] else 0 for _ in range(size)]
        if j in (left+3, left+20):
            y[:size//2+1] = [1]*(size//2+1)
        if not tags[j] and size > 1:
            y[0] = 2  # tie in even blank bins
        v.extend(y)

    def relabel(y, a, b):
        return tuple(swap(t, a if j < split else b) for j, t in enumerate(y))

    def likelihood(y, a, b):
        # Alphabet of size four. Emission probabilities 397/400 or 1/400.
        # Sum over the whole tag histories, with common factors suppressed.
        return sum(397**sum(t == (mark[j]*(a if j < split else b))
                            for j, t in enumerate(y)) for mark in truth)

    key = likelihood(v, 1, 1)
    seen = set()
    for a, b in product(range(1, 4), repeat=2):
        w = relabel(v, a, b)
        assert w not in seen
        seen.add(w)
        classify = []
        for j, size in enumerate(lengths):
            block = [w[i] for i in range(N) if ids[i] == j]
            classify.append(int(2*block.count(0) < size))
            if j in (left+3, left+20):
                assert 2*block.count(a if j == left+3 else b) > size
        assert classify == tags
        assert relabel(w, a, b) == tuple(v)
        assert likelihood(w, a, b) == key
    return len(truth)*len(seen)


if __name__ == "__main__":
    checks = [experiment(L, a, b, L*100+a*10+b)
              for L, a, b in product((1, 2, 3), (0, 8), (0, 9))]
    print(len(checks), "patterns,", sum(checks), "tag and letter configurations")
