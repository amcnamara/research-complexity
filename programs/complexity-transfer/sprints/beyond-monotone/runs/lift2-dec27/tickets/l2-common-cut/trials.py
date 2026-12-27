"""Finite tests of the two directions of exposure and one-map selection."""
from collections import defaultdict
from itertools import permutations
from random import Random


def exposure():
    # A path of three monotone decisions, each the OR of two counts.
    # Lists depend on the particular history at the stopping time.
    n = 7
    rng = Random(53273)
    tests = {i: [(rng.randint(1, 4), rng.randrange(1, 1 << n)) for _ in range(2)]
             for i in range(1, 8)}

    def path(x):
        v = 1
        out = {}
        while v < 8:
            flags = [(x & mask).bit_count() >= t for t, mask in tests[v]]
            chosen = [j for j, bit in enumerate(flags) if bit]
            w = 2*v+int(bool(chosen))
            ids = [chosen[x.bit_count() % len(chosen)]] if chosen else [0, 1]
            out[w] = [tests[v][j][1] for j in ids]
            v = w
        return out, v

    paths = [path(x) for x in range(1 << n)]
    history = defaultdict(list)
    hits = 0
    for perm in permutations(range(n)):
        words = [0]
        for c in perm:
            words.append(words[-1] | 1 << c)
        ranks = [paths[x][1] for x in words]
        assert ranks == sorted(ranks)
        for w in range(2, 16):
            visits = [i for i, x in enumerate(words) if w in paths[x][0]]
            if not visits:
                continue
            assert visits == list(range(visits[0], visits[-1]+1))
            if w % 2:
                index = visits[0]
                past, future = perm[:index], perm[index:]
            else:
                index = visits[-1]
                past, future = perm[index:][::-1], perm[:index][::-1]
            for mask in paths[words[index]][0][w]:
                positions = [j+1 for j, e in enumerate(future) if mask >> e & 1]
                for d, pos in enumerate(positions, 1):
                    hits += 1
                    history[w, past, mask, d, len(positions)].append(pos)
    for (_, past, _, d, g), values in history.items():
        # Do not condition on a future good-order event.
        assert sum(values) * (g+1) == len(values)*d*(n-len(past)+1)
    print("orders, conditional hit times, exact mean identities", 5040, hits, len(history))


def selection(seed, premature=False):
    rng = Random(seed)
    size, copies, k = 192, 3, 4
    inputs = [x for x in range(16) if x.bit_count() in (2, 3)]

    def f(x):
        return x & 3 == 3 or x & 12 == 12

    # Every data group contains one site of each of 16 types and
    # every dummy group has four of each type. Each score is a count.
    # Data types and dummy types agree on late tests. Earlier tests
    # deliberately need not agree within a type.
    pad = list(range(size*copies))
    rng.shuffle(pad)
    tests = {}
    for u in range(1, 1 << k):
        mask = rng.randrange(1, 16)
        dummy = [((i & mask).bit_count() % 2) for i in range(16)]
        coeff = [dummy if u >= 4 else [rng.randint(0, 1) for _ in range(16)]
                 for _ in range(4)]
        good = [rng.randint(0, 1) for _ in pad]
        threshold = rng.randint(0, sum(good)) + 4*copies*sum(dummy)
        tests[u] = dummy, coeff, good, threshold

    def point(x=0, label=0, removed=0):
        return x, label, removed

    def path(block, offset, data):
        # Two exempt decisions. The root reacts to a high no, its right
        # child to restoring all dummy sites of the second group.
        early = int(data[0][0] & 5 == 5)
        second = int(early and data[1][2] == 0)
        p = 2*early+second
        u = 1
        used = []
        for _ in range(k):
            dummy, coeff, _, threshold = tests[u]
            score = counts[u][block*size+offset]
            for x, label, removed in data:
                if removed >= 0:
                    score += 4*sum(dummy) - removed*dummy[label]
                score += sum(c[label] for i, c in enumerate(coeff) if x >> i & 1)
            flag = int(score >= threshold)
            p = p*2+flag
            used.append((u, flag))
            u = 2*u+flag
        return p, used

    counts = {}
    for u, (_, _, good, _) in tests.items():
        values = [0]
        for c in pad:
            values.append(values[-1]+good[c])
        counts[u] = values

    # A negative removal count denotes the entire group still off.
    refs = [point(removed=0 if premature else -1) for _ in range(copies)]
    high = low = tested = trimmed = 0
    floor = 0
    intervals = []
    for block in range(copies):
        refs[block] = point()
        trace = [path(block, j, refs) for j in range(size+1)]
        ranks = [r for r, _ in trace]
        assert ranks == sorted(ranks) and ranks[0] >= floor
        intervals.append((ranks[0], ranks[-1]))
        first, last = {}, {}
        for j, (_, exits) in enumerate(trace):
            for exit_key in exits:
                first.setdefault(exit_key, j)
                last[exit_key] = j
        begin = block*size
        survivor = None
        for j in range(size//3, 2*size//3+1):
            a, exits = trace[j]
            ok = True
            for u, sign in exits:
                edge = (first if sign else last)[u, sign]
                margin = abs(counts[u][begin+j] - counts[u][begin+edge])
                if margin < (2 if u >= 4 else 4):
                    ok = False
            if ok:
                survivor = j, a, exits
                break
            trimmed += 1
        assert survivor is not None
        j, a, exits = survivor
        # Choose any one late cell. The same permutation of sites stays
        # fixed. Only the assignment of source wires and pins changes.
        label = rng.randrange(16)
        trial = []
        for x in inputs:
            data = refs.copy()
            data[block] = point(x, label, 2)
            rank, path_x = path(block, j, data)
            for q, (xx, label_q, removed_q) in enumerate(data):
                if not premature and q > block:
                    assert not xx and removed_q == -1
            if premature and rank < floor:
                return seed, block, j, x, floor, rank
            assert rank >= floor and path_x == exits, (seed, block, j, x, floor, rank, a, path_x, exits)
            assert any(f(y) for y, _, _ in data) == f(x)
            trial.append((rank, x))
            tested += 1
        worst, bad = max((r, x) for r, x in trial if not f(x))
        best = min(r for r, x in trial if f(x))
        if worst > a:
            assert block == 0
            high += 1
            refs[block] = point(bad, label)
            floor = worst
        elif best < a:
            assert block == 1
            low += 1
            floor = a
        else:
            assert block == 2 and worst <= a <= best
            assert all(r == a for r, _ in trial)
    for i in range(k+2):
        hits = sum((b >> i) - (a >> i) + 1 for a, b in intervals)
        assert hits <= (1 << (k+2-i)) + len(intervals)
    return high, low, tested, trimmed


if __name__ == "__main__":
    exposure()
    earlier = selection(0, premature=True)
    assert earlier == (0, 1, 64, 3, 48, 32)
    print("all-on regression, seed, block, offset, x, old rank, new rank", *earlier)
    cases = [selection(i) for i in range(200)]
    print("saved no, restored reference, window words, trimmed indices",
          *(sum(column) for column in zip(*cases)))
