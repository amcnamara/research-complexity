"""Check the layered missed-list construction with explicit selector settings."""

from random import Random


def example(d, width_list, seed):
    # eta = 1/2, so k=ceil(log2(8B)).
    width = 1 << d
    layers = width
    size = width * layers
    steps = (8*width_list-1).bit_length()
    assert steps <= d and 8*steps <= layers
    rng = Random(seed)
    free = set(rng.sample(range(size), size//2))
    # Preassign the lists to favor free sites that could really reach the output.
    misses = [[0] * (steps+1) for _ in range(1 << steps)]
    lists = {}
    for r in range(layers-steps):
        shift = [sum(((s >> j) & 1) << ((r+j) % d) for j in range(steps))
                 for s in range(1 << steps)]
        assert len(set(shift)) == 1 << steps
        for a in range(width):
            target = (r+steps)*width+a
            candidates = [(s, r*width + (a ^ mask)) for s, mask in enumerate(shift)
                          if r*width + (a ^ mask) in free]
            rng.shuffle(candidates)
            lists[target] = {v for _, v in candidates[:width_list]}
            for s, _ in candidates[width_list:]:
                misses[s][r % (steps+1)] += 1
    total = sum(map(sum, misses))
    assert 4*total >= size * (1 << steps)
    s = max(range(1 << steps), key=lambda j: sum(misses[j]))
    offset = max(range(steps+1), key=lambda j: misses[s][j])
    assert 4*(steps+1)*misses[s][offset] >= size

    # Evaluate one control word on source indices. None denotes constant zero.
    values = [None] * size
    hits = []
    for r in range(offset, layers-steps, steps+1):
        for a in range(width):
            values[r*width+a] = r*width+a
        for j in range(steps):
            t = r+j
            mask = ((s >> j) & 1) << (t % d)
            for a in range(width):
                values[(t+1)*width+a] = values[t*width+(a ^ mask)]
        for a in range(width):
            target = (r+steps)*width+a
            value = values[target]
            if value in free and value not in lists[target]:
                hits.append(value)
    assert len(set(hits)) == len(hits) == misses[s][offset]
    print("sites, B, k, lower ceiling, missed", size, width_list, steps,
          (size+4*(steps+1)-1)//(4*(steps+1)), len(hits))


if __name__ == "__main__":
    for d, B in [(6, 2), (6, 8), (7, 11), (8, 16), (8, 32)]:
        example(d, B, 17*d+B)
