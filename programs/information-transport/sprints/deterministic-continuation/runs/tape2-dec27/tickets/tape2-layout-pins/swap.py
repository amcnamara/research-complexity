"""Single-edge substitution through pauses, a final advance and marker work."""
from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import comb


def run(bits, edge):
    # Small finite controller, with stage and loop counters in its state.
    data = defaultdict(int)
    pos, state = 0, 0
    ports, owner = [], []
    cost = [[0, 0], [0, 0]]
    for i, x in enumerate(bits + (2,)):
        late = int(i >= len(bits)-1)
        marker = (x == 2)
        for step in range(6 if marker else 2):
            side = int(pos > edge)
            cost[late][side] += 1
            val = data[pos]
            if marker:
                move = (-1, -1, 1, 1, -1, 1)[step]
                state ^= val
            else:
                move = 1 if (i//5)%2 == 0 else -1
                if step == 0:
                    data[pos] = x
                else:
                    state ^= x ^ val
                    data[pos] = x
                    owner.append(side)
            pos += move
            advance = (step == 1 and not marker)
            if side != int(pos > edge):
                ports.append((side, i, step, state, x if not advance else None))
    key = (tuple(ports), tuple(map(tuple, cost)), state, bits[-1])
    ends = tuple(tuple(sorted((p, v) for p, v in data.items() if (p > edge) == j))
                 for j in (0, 1))
    return key, tuple(owner), ends


def replay():
    checked = changed = 0
    for edge in (2, 4, 6):
        groups = defaultdict(list)
        rows = {}
        for x in product((0, 1), repeat=10):
            rows[x] = run(x, edge)
            groups[rows[x][0]].append(x)
        for key, family in groups.items():
            for a, b in product(family, repeat=2):
                _, side, before = rows[a]
                _, other, after = rows[b]
                assert side == other
                mixed = tuple((a, b)[s][i] for i, s in enumerate(side))
                assert rows[mixed] == (key, side, (before[0], after[1]))
                checked += 1
                changed += mixed != a and mixed != b
    assert changed > 0
    print("ordered half swaps, changing both inputs", checked, changed)

    # A held input deposits a bit on the left before crossing without
    # changing control. The right half then reads and consumes that bit.
    def deposit(bit):
        return bit, bit
    assert (deposit(0)[0], deposit(1)[1]) not in (deposit(0), deposit(1))


def cuts():
    width = 1
    tests = 0
    # Positions are a multiset of departure sites, sorted spatially.
    for sites in combinations_with_replacement(range(7), 8):
        if max(sum(j <= i <= j+width for i in sites) for j in range(7)) >= 4:
            continue
        good = [e for e in range(6) if 2 <= sum(i <= e for i in sites) <= 6]
        assert len(good) >= width+1
        tests += 1
    assert tests
    print("spatial quantile tests", tests)


def overlaps():
    # The mixed observation sees the first seed on the left and the
    # second on the right, with every common index read on both sides.
    tests = 0
    for m in range(1, 6):
        seeds = list(product((0, 1), repeat=m))
        for a, b, z in product(seeds, repeat=3):
            ham = lambda x, y: sum(u != v for u, v in zip(x, y))
            assert ham(a, z) + ham(b, z) >= ham(a, b)
            tests += 1
    for n in (32, 64, 128, 256, 512):
        c = 31*n//32
        assert (1 << (n-c))*sum(comb(c, i) for i in range(n//8+1)) < (1 << (2*n//3))
    print("mixed patterns, ball bounds", tests, 5)


if __name__ == "__main__":
    replay()
    cuts()
    overlaps()
