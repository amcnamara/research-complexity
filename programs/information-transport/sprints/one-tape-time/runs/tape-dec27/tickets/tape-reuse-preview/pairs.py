"""Check common targets including those outside the early rows."""
from collections import Counter
from itertools import combinations
from random import Random
from diagonal import destinations


def edges(k, r):
    size = k*r
    out = []
    for e in (0, 1):
        targets = [[] for _ in range(k*k)]
        for v in range(size):
            dest = destinations(k, v)
            for j in (0, 1+2*e, 2+2*e):
                targets[dest[j]].append((v, j))
        for w, ports in enumerate(targets):
            assert len(ports) <= 3
            for ((v, j), (u, h)) in combinations(ports, 2):
                out.append((e, w, v, j, u, h))
    assert max(Counter(x for _, _, v, _, u, _ in out for x in (v, u)).values()) <= 12
    sites = {(e, v, u) for e, _, v, _, u, _ in out}
    for v in range(size):
        a, c = divmod(v, k)
        if a+1 < r:
            assert (0, v, v+k) in sites
        w = a*k+(c+1) % k
        assert (1, v, w) in sites or (1, w, v) in sites
        for j, u in enumerate(destinations(k, v)[1:]):
            if u < size:
                assert (j//2, v, u) in sites or (j//2, u, v) in sites
    return out


def check(path, pairs, width):
    n = len(path)
    order = sorted(range(n), key=lambda i: path[i][0])
    left = set(order[:n//2])
    pos = path[order[n//2-1]][0]
    near = sum(abs(z[0]-pos) <= width for z in path)
    motion = sum(abs(x-y) for z in path for x, y in zip(z, z[1:]))
    cut = sum((v in left) != (u in left) for _, _, v, j, u, h in pairs)
    assert cut > 0
    long = [0, 0]
    for e, w, v, j, u, h in pairs:
        long[e] += abs(path[v][j]-path[u][h]) >= width
    assert width*cut <= width*(12*near+sum(long))+24*motion
    wrong = 1-int(long[1] < long[0])
    heavy_count = light_count = 0
    for a in range(width):
        tiles = [[(x-a)//width for x in z] for z in path]
        pop = Counter(z[0] for z in tiles)
        big = min(pop, key=lambda i: (-pop[i], i))
        # Replace sigma*p by the actual cut (stronger local test).
        if 72*pop[big] > cut:
            heavy_count += 1
        else:
            light_count += 1
            big = None
        # Count only forced targets. Let y choose its best late
        # position without paying anything for that choice.
        split = {v for v in range(n) if tiles[v][0] == big}
        for e, w, v, j, u, h in pairs:
            if e == wrong and tiles[v][j] != tiles[u][h]:
                split.add(w)
        assert long[wrong] <= 3*len(split)
        assert cut*width <= 72*(width*len(split)+motion)
    return heavy_count, light_count


def main():
    rng = Random(1453)
    graphs = external = heavy = light = 0
    for k in range(2, 35):
        for r in range(1, k+1):
            arc = edges(k, r)
            external += sum(w >= k*r for _, w, *_ in arc)
            graphs += 1
            if r not in {k, (k+1)//2, (k+3)//4}:
                continue
            n = k*r
            for width in (1, 3, 7):
                for path in (
                    [[0]*5 for _ in range(n)],
                    [[i*width]*5 for i in range(n)],
                    [[(i % k)*width]*5 for i in range(n)],
                    [[w*width for w in destinations(k, i)] for i in range(n)],
                    [[rng.randint(-n, n) for _ in range(5)] for _ in range(n)],
                ):
                    h, l = check(path, arc, width)
                    heavy += h
                    light += l
    print("strips, pairs at external targets, heavy offsets, light offsets",
          graphs, external, heavy, light)


if __name__ == "__main__":
    main()
